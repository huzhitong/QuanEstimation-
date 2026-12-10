@echo off
chcp 65001 >nul
setlocal
title QuanEstimation Teaching - http://127.0.0.1:8001
set "QE_TEACHING_ROOT=D:\app\Users\Administrator\Documents\ChatGPT\作业\QuanEstimation-teaching"
cd /d "%~dp0"
if not exist "%QE_TEACHING_ROOT%\.venv\Scripts\python.exe" goto missing
"%QE_TEACHING_ROOT%\.venv\Scripts\python.exe" "%~dp0start_console.py" %*
set "QE_LAUNCH_STATUS=%errorlevel%"
if "%QE_LAUNCH_STATUS%"=="10" goto run
exit /b %QE_LAUNCH_STATUS%
:run
call "%QE_TEACHING_ROOT%\start.bat"
exit /b %errorlevel%
:missing
echo 未找到教学版自带的 Python，请检查项目文件夹是否被移动或删除。
echo 项目位置：%QE_TEACHING_ROOT%
echo 不需要另外安装 Python。请保留此窗口，将提示发给我。
exit /b 1
