// Compiled only on an operator-controlled solo station. Never ship this build.
#include <chrono>
#include "doom_sprint.h"

static doom_sprint sprint{};

static lab_station station{};

void DeltaReset(bool enabled,const char *map)
{
    const char *root=enabled ? getenv("OASIS_RANKED_ROUNDS") : nullptr;
    const char *ranked=getenv("OASIS_RANKED_ODOOM_MAP");
    lab_start(&station,!strcmp(map,"OWDELTA") ? root : nullptr);
    ds_reset(&sprint,ranked && !strcmp(map,ranked) && strcmp(map,"OWDELTA") ? root : nullptr);
}

bool DeltaUse(bool generator,char message[160])
{
    auto now=std::chrono::system_clock::now().time_since_epoch();
    return lab_use(&station,generator,std::chrono::duration_cast<std::chrono::milliseconds>(now).count(),message)!=0;
}

bool DeltaPoll(char message[160])
{
    auto now=std::chrono::system_clock::now().time_since_epoch();
    if(sprint.root[0]) return ds_tick(&sprint,std::chrono::duration_cast<std::chrono::milliseconds>(now).count(),message)!=0;
    return lab_poll(&station,std::chrono::duration_cast<std::chrono::milliseconds>(now).count(),message)!=0;
}

void DeltaMonster(uint32_t spawn,const char *species)
{
    auto now=std::chrono::system_clock::now().time_since_epoch();
    ds_credit(&sprint,spawn,species,std::chrono::duration_cast<std::chrono::milliseconds>(now).count());
}
