"""Compile the ODOOM shared lock handler with a controlled inventory reply."""
from pathlib import Path
import subprocess
import sys
import tempfile

source = (Path(__file__).parent/"src/uzdoom_ogengine_integration.cpp").read_text(encoding="utf8")
callback = source[source.index("struct ODoorRequest"):source.index("static bool ODOOM_AnyStarPopupOpenForHudToggle", source.index("struct ODoorRequest"))]
handler = source[source.index("#define ODOOM_BT_USE"):source.index("/** Read-only check for HUD/status bar")]
setup = r"""
#include <cassert>
#include <string>
struct AActor {} player,other;
struct player_t { AActor* mo=&player; struct { int buttons=2; } cmd; } seat;
struct FLevelLocals {
    struct { const char* GetChars() const {return "map";} } MapName;
    player_t *GetConsolePlayer() {return &seat;}
} level,second;
static FLevelLocals *primaryLevel=&level;
static bool g_star_initialized=true;
static std::string g_star_effective_avatar_id="first",g_star_effective_username="avatar";
static int result=0,requests=0;
static bool ogengine_sync_use_item_get_result(int *s,char*,size_t) {*s=result; return true;}
static void ODOOM_RefreshOverlayFromClient() {}
static void ODOOM_SetToastMessage(const char*) {}
static bool StarTryInitializeAndAuthenticate(bool) {return true;}
static void StarLogRuntimeAuthFailureOnce(const char*) {}
static const char *ogengine_get_last_error(){return "";}
static int ogengine_sync_use_item_in_progress(){return 0;}
static bool ODOOM_STAR_HasKeycard(int,const char **key) {*key="red keycard"; return true;}
static bool KeyNameContainsKeycard(int key,const char*) {return key==1;}
static void ogengine_sync_use_item_start(const char*,const char*,void (*)(void*),void*) {requests++;}
"""
cases = r"""
#define USE() UZDoom_STAR_CheckDoorAccess(&player,1,0)
int main() {
    assert(!UZDoom_STAR_CheckDoorAccess(&other,1,0));
    seat.cmd.buttons=0;
    assert(!USE() && requests==0);
    seat.cmd.buttons=2;
    assert(!USE() && !USE() && requests==1);
    ODOOM_OnUseItemDone(nullptr);
    assert(!USE() && requests==2);
    result=1;
    g_star_effective_avatar_id="second";
    ODOOM_OnUseItemDone(nullptr);
    assert(!USE() && requests==3);
    primaryLevel=&second;
    ODOOM_OnUseItemDone(nullptr);
    assert(!USE() && requests==4);
    ODOOM_OnUseItemDone(nullptr);
    assert(!UZDoom_STAR_CheckDoorAccess(&player,2,0));
    assert(!UZDoom_STAR_CheckDoorAccess(&player,1,1));
    assert(USE() && requests==4);
    assert(!USE() && requests==5);
}
"""
with tempfile.TemporaryDirectory() as tmp:
    file = Path(tmp)/"lock.cpp"
    file.write_text(setup+callback+handler+cases, encoding="utf8")
    exe = file.with_suffix(".exe")
    subprocess.run([*(sys.argv[1:] or ["c++"]), "-std=c++17", "-Wall", "-Werror",
                    str(file), "-o", str(exe)], check=True)
    subprocess.run([str(exe)], check=True)
    print("Shared lock receipts passed")
