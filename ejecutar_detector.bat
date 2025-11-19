@echo off
REM ============================================
REM Script para ejecutar detector de rostros
REM ============================================

REM Ir a la carpeta del proyecto
cd /d "C:\Users\COMPUTOCKS\Vision Artificial"

REM Activar entorno virtual
call vision_env\Scripts\activate.bat

REM Ejecutar el script de Python
python detector_rostros.py

REM Desactivar entorno
call deactivate

REM Registrar en log (opcional)
echo [%date% %time%] Ejecucion completada >> ejecucion.log