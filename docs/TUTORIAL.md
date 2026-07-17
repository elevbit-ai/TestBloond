# Tutorial — Test Bloond

**Autor:** Joaquim Pedro de Morais Filho  
**Website:** https://usacomment.com  
**E-mail:** zicutake@mail.ru  

## Aviso

O **Test Bloond** é um software de **estudo** (visão computacional / análise cromática de imagens).  
**Não é dispositivo médico.** Não diagnostica HIV nem qualquer doença.

## Instalação rápida

```powershell
cd C:\Users\franc\TestBloond
python -m pip install -r requirements.txt
python app\main.py
```

## Gerar EXE

```powershell
powershell -ExecutionPolicy Bypass -File scripts\build_exe.ps1
```

Saída: `dist\TestBloond\TestBloond.exe`  
Atalhos: `dist\Abrir_TestBloond.bat` e Área de Trabalho `TestBloond.bat`

## Website

Abra `website\index.html` e `website\tutorial.html` no navegador.

## GitHub

```powershell
powershell -ExecutionPolicy Bypass -File scripts\publish_github.ps1
```

## Uso do app

1. Abrir imagem (preferência 4K nítida)  
2. Analisar espectro de cor  
3. Ler resumo educacional PT/EN  
4. Exportar JSON se desejar  

## Contato

- usacomment.com  
- zicutake@mail.ru  
