# Test Bloond

**Software educacional de análise cromática de imagens (estudo de visão computacional)**  
por **Joaquim Pedro de Morais Filho**

| | |
|---|---|
| Website | [usacomment.com](https://usacomment.com) |
| E-mail | zicutake@mail.ru |
| Versão | 1.0.0 |
| Local no PC | `C:\Users\franc\TestBloond` |

## Aviso importante

> **Test Bloond NÃO é um dispositivo médico.**  
> Não diagnostica HIV nem qualquer outra doença.  
> Não substitui exames laboratoriais nem profissionais de saúde.  
> Os resultados descrevem apenas propriedades de **cor da imagem** para fins de **estudo**.

## O que o sistema faz

1. Carrega uma fotografia (idealmente **4K nítida**)
2. Calcula métricas RGB / HSV, brilho, saturação e faixas de matiz (espectro educacional)
3. Apresenta um relatório em linguagem de estudo (PT e EN)
4. Exporta JSON e histograma opcional

## Estrutura

```
TestBloond/
├── app/                 # Aplicativo desktop (Python)
│   ├── main.py
│   ├── analysis.py
│   └── assets/          # Ícone e imagens 4K
├── website/             # Site local + tutorial HTML
├── docs/TUTORIAL.md
├── scripts/             # Build EXE e publicação GitHub
├── dist/                # TestBloond.exe (após build)
└── requirements.txt
```

## Executar

```powershell
cd C:\Users\franc\TestBloond
python -m pip install -r requirements.txt
python app\main.py
```

## Gerar EXE

```powershell
powershell -ExecutionPolicy Bypass -File scripts\build_exe.ps1
```

Executável: `dist\TestBloond\TestBloond.exe`  
Atalho: `dist\Abrir_TestBloond.bat` (e na Área de Trabalho: `TestBloond.bat`)

## Website

Abra no navegador:

- `website/index.html`
- `website/tutorial.html`

## Assets 4K

Imagens nítidas em 3840×2160 (e ícone 2048×2048) em:

- `website/assets/*-4k.jpg`
- `app/assets/`

## Licença de uso do estudo

Uso educacional e de demonstração. O autor e colaboradores não se responsabilizam por uso clínico indevido.

## Contato

- **Joaquim Pedro de Morais Filho**
- https://usacomment.com
- zicutake@mail.ru
