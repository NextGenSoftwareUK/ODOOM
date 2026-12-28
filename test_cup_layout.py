"""Exercise the popup's layout arithmetic with a mock font. Run with zig c++ or c++."""
from pathlib import Path
import subprocess
import sys
import tempfile

source = (Path(__file__).parent/"wadsrc/static/zscript/ui/statusbar/odoom_inventory_popup.zs").read_text(encoding="utf8")
helper = source[source.index("private ui void DrawCupLine"):source.index("override void RenderOverlay")]
helper = helper.replace("private ui void", "void")
start = source.index("if (f.StringWidth(cupLine)")
status = source[start:source.index("screen.DrawText(f, Font.CR_WHITE", start)]
start = source.index("int xpW = f.StringWidth(xpText)")
xp = source[start:source.index("}", start)]
mock = r"""
#include <cassert>
#include <string>
struct String : std::string {
    using std::string::string;
    String(const std::string& s):std::string(s){}
    int Length() const {return int(size());}
    String Mid(int i,int n=-1) const {return substr(i,n);}
    String Left(int n) const {return substr(0,n);}
};
struct Font {
    int width;
    int StringWidth(const String& s) const {return width*s.Length();}
};
enum {DTA_VirtualWidth,DTA_VirtualHeight,DTA_FullscreenScale,FSMode_ScaleToFit43,DTA_ScaleX,DTA_ScaleY};
struct {
    std::string shown;
    int limit;
    void DrawText(Font f,int,int x,int y,String text,int,int,int,int,int,int,int,double sx,int,double sy) {
        assert(x>=0 && x+f.StringWidth(text)*sx<=limit+0.001);
        assert(y+10*sy<81 && sx>0 && sx==sy);
        shown+=text;
    }
} screen;
"""
body = (status+xp).replace("Font.CR_GREEN","0").replace("Font.CR_GOLD","0")
program = mock+helper+"""
int main(){
    for(int width=4;width<=12;++width) for(int n=1;n<=95;++n){
        Font f{width};
        String cupLine(n,'a'),xpText("XP: 99999999  Karma: 99999999");
        if(n>20) cupLine[n/2+2]=' ';
        screen.limit=278;
        screen.shown.clear();
""" + body.replace("int xpW", "assert(screen.shown==cupLine); screen.limit=318; int xpW") + """
        assert(screen.shown==cupLine+xpText);
    }
}
"""
with tempfile.TemporaryDirectory() as folder:
    src = Path(folder)/"hud.cpp"
    exe = Path(folder)/"hud.exe"
    src.write_text(program,encoding="utf8")
    subprocess.run([*(sys.argv[1:] or ["c++"]),"-std=c++17",str(src),"-o",str(exe)],check=True)
    subprocess.run([str(exe)],check=True)
print("855 mocked font and status cases passed")
