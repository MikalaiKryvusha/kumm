// Link the original option reader only. A timer models readiness after 70 seconds.
#include <Windows.h>
#include <fstream>
#include "obse64_loader/Options.h"
#include "obse64_common/Log.h"

void DebugLog::log(LogLevel, const char*, va_list) {}

int main(int argc, char** argv)
{
    if (!g_options.Read(argc, argv)) return 1;
    auto timer = CreateWaitableTimerW(nullptr, TRUE, nullptr);
    LARGE_INTEGER delay{};
    delay.QuadPart = -700000000LL;
    auto begin = GetTickCount64();
    if (!timer || !SetWaitableTimer(timer, &delay, 0, nullptr, nullptr, FALSE)) return 2;
    auto result = WaitForSingleObject(timer, g_options.m_noTimeout ? INFINITE : 1000 * 60);
    auto elapsed = GetTickCount64() - begin;
    CloseHandle(timer);
    if (result != WAIT_OBJECT_0 && result != WAIT_TIMEOUT) return 3;
    std::ofstream out("wait.txt");
    out << (result == WAIT_OBJECT_0 ? "ready " : "timeout ") << g_options.m_noTimeout << ' ' << elapsed;
    return out.good() ? 0 : 4;
}
