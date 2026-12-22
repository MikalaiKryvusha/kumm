// game_sound.exe <process id> <seconds> <new file.wav>
//
// Records the sound of ONE process and its children, so the voices of other programs do not get into the recording.
// Windows calls this process loopback: ActivateAudioInterfaceAsync with AUDIOCLIENT_ACTIVATION_TYPE_PROCESS_LOOPBACK,
// Windows 10 build 20348 and later. The virtual device cannot name a format, so the caller asks for one: 48 kHz, two
// channels, 16 bit. Packets come only while the process plays something. A gap is filled with silence by the clock of the
// device, otherwise picture and sound would drift apart. Build: build.cmd. [TESTED: see README.md]
#include <windows.h>
#include <audioclient.h>
#include <audioclientactivationparams.h>
#include <mmdeviceapi.h>
#include <wrl/implements.h>
#include <cstdio>
#include <cstdlib>
#include <vector>

using namespace Microsoft::WRL;

struct Activated : RuntimeClass<RuntimeClassFlags<ClassicCom>, FtmBase, IActivateAudioInterfaceCompletionHandler> {
    HANDLE done = CreateEventW(nullptr, TRUE, FALSE, nullptr);
    ComPtr<IAudioClient> client;
    HRESULT result = E_PENDING;
    STDMETHOD(ActivateCompleted)(IActivateAudioInterfaceAsyncOperation* operation) override {
        ComPtr<IUnknown> made;
        HRESULT inner = E_FAIL;
        result = operation->GetActivateResult(&inner, &made);
        if (SUCCEEDED(result)) result = inner;
        if (SUCCEEDED(result)) result = made.As(&client);
        SetEvent(done);
        return S_OK;
    }
};

static int fail(const char* step, HRESULT code) {
    std::fprintf(stderr, "%s failed: 0x%08lX\n", step, static_cast<unsigned long>(code));
    return 1;
}

int wmain(int count, wchar_t** words) {
    if (count != 4) {
        std::fprintf(stderr, "game_sound.exe <process id> <seconds> <new file.wav>\n");
        return 2;
    }
    const DWORD process = wcstoul(words[1], nullptr, 10);
    const double seconds = _wtof(words[2]);
    if (!process || seconds <= 0 || seconds > 3600) return fail("arguments", E_INVALIDARG);
    HANDLE alive = OpenProcess(SYNCHRONIZE, FALSE, process);
    if (!alive) return fail("OpenProcess", HRESULT_FROM_WIN32(GetLastError()));

    HRESULT hr = CoInitializeEx(nullptr, COINIT_MULTITHREADED);
    if (FAILED(hr)) return fail("CoInitializeEx", hr);
    AUDIOCLIENT_ACTIVATION_PARAMS wanted{};
    wanted.ActivationType = AUDIOCLIENT_ACTIVATION_TYPE_PROCESS_LOOPBACK;
    wanted.ProcessLoopbackParams.TargetProcessId = process;
    wanted.ProcessLoopbackParams.ProcessLoopbackMode = PROCESS_LOOPBACK_MODE_INCLUDE_TARGET_PROCESS_TREE;
    PROPVARIANT box{};
    box.vt = VT_BLOB;
    box.blob.cbSize = sizeof(wanted);
    box.blob.pBlobData = reinterpret_cast<BYTE*>(&wanted);
    auto handler = Make<Activated>();
    ComPtr<IActivateAudioInterfaceAsyncOperation> operation;
    hr = ActivateAudioInterfaceAsync(VIRTUAL_AUDIO_DEVICE_PROCESS_LOOPBACK, __uuidof(IAudioClient), &box, handler.Get(), &operation);
    if (FAILED(hr)) return fail("ActivateAudioInterfaceAsync", hr);
    if (WaitForSingleObject(handler->done, 10000) != WAIT_OBJECT_0) return fail("activation", HRESULT_FROM_WIN32(WAIT_TIMEOUT));
    if (FAILED(handler->result)) return fail("activation", handler->result);

    WAVEFORMATEX format{WAVE_FORMAT_PCM, 2, 48000, 48000 * 4, 4, 16, 0};
    auto& client = handler->client;
    hr = client->Initialize(AUDCLNT_SHAREMODE_SHARED, AUDCLNT_STREAMFLAGS_LOOPBACK | AUDCLNT_STREAMFLAGS_EVENTCALLBACK, 2000000, 0, &format, nullptr);
    if (FAILED(hr)) return fail("Initialize", hr);
    HANDLE ready = CreateEventW(nullptr, FALSE, FALSE, nullptr);
    ComPtr<IAudioCaptureClient> capture;
    if (FAILED(hr = client->SetEventHandle(ready))) return fail("SetEventHandle", hr);
    if (FAILED(hr = client->GetService(IID_PPV_ARGS(&capture)))) return fail("GetService", hr);

    LARGE_INTEGER tick, begin, now;
    QueryPerformanceFrequency(&tick);
    std::vector<BYTE> sound;
    const size_t total = static_cast<size_t>(seconds * format.nSamplesPerSec) * format.nBlockAlign;
    sound.reserve(total);
    if (FAILED(hr = client->Start())) return fail("Start", hr);
    QueryPerformanceCounter(&begin);
    size_t heard = 0;
    bool gone = false;
    for (;;) {
        WaitForSingleObject(ready, 50);
        UINT32 frames = 0;
        while (SUCCEEDED(capture->GetNextPacketSize(&frames)) && frames) {
            BYTE* data = nullptr;
            DWORD flags = 0;
            UINT64 time = 0;
            if (FAILED(hr = capture->GetBuffer(&data, &frames, &flags, nullptr, &time))) return fail("GetBuffer", hr);
            // time is the clock of the first sample in units of 100 ns.
            const double at = time / 1e7 - static_cast<double>(begin.QuadPart) / tick.QuadPart;
            const size_t place = at > 0 ? static_cast<size_t>(at * format.nSamplesPerSec) * format.nBlockAlign : 0;
            // 20 ms of difference are the jitter of the packets and no gap.
            if (place > sound.size() + 960 * format.nBlockAlign) sound.resize(place);
            const size_t size = static_cast<size_t>(frames) * format.nBlockAlign;
            if (flags & AUDCLNT_BUFFERFLAGS_SILENT) sound.resize(sound.size() + size);
            else {
                sound.insert(sound.end(), data, data + size);
                heard += size;
            }
            capture->ReleaseBuffer(frames);
        }
        QueryPerformanceCounter(&now);
        gone = WaitForSingleObject(alive, 0) == WAIT_OBJECT_0;
        if (gone || static_cast<double>(now.QuadPart - begin.QuadPart) / tick.QuadPart >= seconds) break;
    }
    client->Stop();
    sound.resize(total);

    FILE* file = nullptr;
    if (_wfopen_s(&file, words[3], L"wbx")) return fail("the file exists or cannot be made", E_FAIL);
    const DWORD size = static_cast<DWORD>(sound.size()), riff = 36 + size, chunk = 16;
    std::fwrite("RIFF", 1, 4, file);
    std::fwrite(&riff, 4, 1, file);
    std::fwrite("WAVEfmt ", 1, 8, file);
    std::fwrite(&chunk, 4, 1, file);
    std::fwrite(&format, 1, 16, file);
    std::fwrite("data", 1, 4, file);
    std::fwrite(&size, 4, 1, file);
    const bool whole = std::fwrite(sound.data(), 1, size, file) == size;
    if (std::fclose(file) || !whole) return fail("writing", E_FAIL);
    std::printf("recorded %.2f s, %.2f s of them with sound%s\n", static_cast<double>(size) / format.nAvgBytesPerSec,
                static_cast<double>(heard) / format.nAvgBytesPerSec, gone ? ", the process ended" : "");
    return heard ? 0 : 3;
}
