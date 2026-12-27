// Compiled only on an operator-controlled solo station. Never ship this build.
#include <chrono>
#include "delta_station.h"

static lab_station station{};

void DeltaReset(bool enabled)
{
    lab_start(&station,enabled ? getenv("OASIS_RANKED_ROUNDS") : nullptr);
}

bool DeltaUse(bool generator,char message[160])
{
    auto now=std::chrono::system_clock::now().time_since_epoch();
    return lab_use(&station,generator,std::chrono::duration_cast<std::chrono::milliseconds>(now).count(),message)!=0;
}

bool DeltaPoll(char message[160])
{
    auto now=std::chrono::system_clock::now().time_since_epoch();
    return lab_poll(&station,std::chrono::duration_cast<std::chrono::milliseconds>(now).count(),message)!=0;
}
