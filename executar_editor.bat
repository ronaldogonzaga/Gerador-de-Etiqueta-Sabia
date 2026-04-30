@echo off
title Iniciador Editor Sabia
cls

echo ======================================================
echo   Iniciando o Editor de Etiquetas Sabia
echo ======================================================

:: Verifica se o Python esta instalado
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERRO] Python nao encontrado no PATH do sistema.
    echo Por favor, instale o Python para continuar.
    pause
    exit
)

:: Instalacao silenciosa das dependencias necessarias
echo Verificando dependencias (Pillow e ReportLab)...
pip install pillow reportlab --quiet

:: Executa o editor
echo Abrindo o editor...
python etiquetas.py

if %errorlevel% neq 0 (
    echo.
    echo [AVISO] O programa fechou com um erro.
    pause
)

exit