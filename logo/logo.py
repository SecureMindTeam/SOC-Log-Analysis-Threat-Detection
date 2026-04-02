from rich import print
import pyfiglet

def secure_mind_team_format():
    # تم إصلاح علامات التنصيص وتغيير العنوان ليتناسب مع المشروع
    print(f"\n[bold italic white on red]{'-' * 30} SSH Threat Detection {'-' * 30}[/]")
    print("[blue]*[/blue]" * 79)
    print(pyfiglet.figlet_format("SecureMind Team", justify="center"))
    print("[blue]*[/blue]" * 79)
