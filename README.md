# Editor de Etiquetas Sabiá

Editor visual para criar e gerar etiquetas em PDF com layout personalizado.

## Recursos

- **Preview visual** — Visualize as etiquetas antes de gerar o PDF
- **Arrastar elementos** — Mova logo, texto e número livremente na etiqueta
- **Configurações ajustáveis**:
  - Dimensões da etiqueta (largura/altura)
  - Espaçamento horizontal e vertical
  - Fonte, tamanho e estilo (negrito)
  - Sequência numérica inicial e final
  - Mostrar/ocultar logo
- **Validação** — Verifica se a sequência final é maior ou igual à inicial
- **Contagem dinâmica** — Mostra o total de etiquetas a gerar

## Instalação

```bash
pip install reportlab pillow
```

## Uso

```bash
python Etiquetas.py
```

## Controles

- **Arrastar** — Clique e segure para mover logo, texto ou número
- **SALVAR** — Salva as configurações em `config_etiquetas.ini`
- **PDF** — Gera o arquivo PDF com as etiquetas

## Arquivo de Configuração

As configurações são salvas em `config_etiquetas.ini`:

```ini
[Layout]
x = 10
y = 10
largura_cm = 7.2
altura_cm = 14.2
gap_x = 5
gap_y = 2
logo_x_rel = 10.0
logo_y_rel = 34.6
texto = BEM VINDO
num_ini = 80
num_fim = 100
tamanho_txt = 15
tamanho_num = 90
fonte_familia = Arial
num_x_rel = 36.6
num_y_rel = 118.0
txt_x_rel = 37.0
txt_y_rel = 10.3
fonte_txt = Arial
fonte_num = Arial
bold_txt = 1
bold_num = 1
```

## Requisitos

- Python 3.x
- reportlab
- Pillow (PIL)