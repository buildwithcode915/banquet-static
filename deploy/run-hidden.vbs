Option Explicit
Dim args, shell, command, result
Set args = WScript.Arguments
If args.Count <> 2 Then WScript.Quit 2
Set shell = CreateObject("WScript.Shell")
command = """" & args(0) & """ -NoProfile -NonInteractive -ExecutionPolicy Bypass -File """ & args(1) & """"
result = shell.Run(command, 0, True)
WScript.Quit result
