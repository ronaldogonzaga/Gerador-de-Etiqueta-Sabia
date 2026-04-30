@echo off
:: Garante que estamos na branch correta
git branch -M main

git add .
set /p msg="Digite a mensagem do commit: "
git commit -m "%msg%"

:: O rebase e util para evitar conflitos se voce editar algo direto no site do GitHub
echo Sincronizando com o servidor...
git pull origin main --rebase

echo Enviando arquivos...
git push origin main

if %errorlevel% neq 0 (
    echo [ERRO] Falha ao enviar. Verifique sua conexao ou credenciais.
) else (
    echo [SUCESSO] Projeto atualizado no GitHub!
)
pause