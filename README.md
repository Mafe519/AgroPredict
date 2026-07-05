# AgroPredict — Sistema Especialista de Diagnóstico do Maracujá

> Trabalho de Conclusão de Curso — Inteligência Artificial e Visão Computacional aplicadas à Agricultura

## Visão do Produto

Para técnicos agrícolas que prestam assistência a produtores de maracujá e enfrentam dificuldades no diagnóstico rápido de doenças e no cálculo correto da dosagem de defensivos, o **AgroPredict** é um sistema especialista de apoio à decisão que identifica patologias do maracujazeiro por meio de análise de imagens e gera automaticamente recomendações de tratamento.

Diferente de guias técnicos e aplicativos agrícolas que apenas identificam doenças ou apresentam recomendações genéricas, nosso produto **integra diagnóstico por imagem com o cálculo automático da quantidade exata de defensivos conforme a área da lavoura**, gerando uma prescrição personalizada pronta para uso em campo.

---

## Funcionalidades

- **Diagnóstico por imagem** — captura ou seleção de foto do fruto via câmera do dispositivo
- **Detecção e classificação** com modelo YOLO treinado para três categorias:
  - `fruit_brownspot` — Mancha Parda
  - `fruit_woodiness` — Endurecimento dos Frutos
  - `fruit_healthy` — Fruto Saudável
- **Geração de receituário agronômico** com dose calculada conforme a área informada
- **Exportação em PDF** do receituário para uso em campo
- **Base de defensivos agrícolas** própria, com ingrediente ativo, grupo químico, dose e intervalo de segurança

---

## Arquitetura do Sistema

O AgroPredict é composto por três camadas principais:

```
┌─────────────────────────────────────────────────────┐
│              App Mobile (KivyMD)                    │
│  Apresentação → ViewModels → UseCases → Repository  │
└────────────────────────┬────────────────────────────┘
                         │ HTTP (httpx)
┌────────────────────────▼────────────────────────────┐
│              Backend API (FastAPI)                  │
│   /predict/  →  Modelo YOLO  →  Base de Dados       │
└────────────────────────┬────────────────────────────┘
                         │
┌────────────────────────▼────────────────────────────┐
│          Núcleo de IA (Ultralytics YOLO11)          │
│   Dataset Roboflow → Treinamento → Inferência       │
└─────────────────────────────────────────────────────┘
```

### App Mobile

Padrão **MVVM + Clean Architecture**:

```
app/
├── main.py                         # Ponto de entrada KivyMD
├── presentation/
│   ├── screens/                    # Telas (Home, Preview, Result, Receituário)
│   └── viewmodels/                 # Lógica de apresentação
├── domain/
│   ├── entities/                   # Doenca, Produto, Receituario
│   └── usecases/                   # PredictDisease, GetProducts, GeneratePDF
├── data/
│   ├── repositories/               # Acesso a dados (doença, produto, receituário)
│   └── database/                   # SQLite + seeds dos defensivos
├── services/
│   ├── api_service.py              # Comunicação com o backend FastAPI
│   ├── image_service.py            # Captura e pré-processamento de imagens
│   └── pdf_service.py              # Geração de receituário em PDF
└── assets/                         # Fontes e ícones
```

### Backend API (FastAPI)

```
src/
├── api/
│   └── api.py                      # Endpoints REST
├── models/
│   ├── train.py                    # Script de treinamento v1
│   ├── train_v2.py                 # Script de treinamento v2 (otimizado)
│   ├── predict.py                  # Inferência standalone
│   └── predict_v2.py / v3.py
└── data/
    └── organize_dataset.py         # Organização do dataset para YOLO
```

### Endpoints da API

| Método | Rota | Descrição |
|--------|------|-----------|
| `GET` | `/health` | Status da API e do modelo |
| `POST` | `/predict/` | Envia imagem, retorna diagnóstico |
| `GET` | `/doencas/{classe}/info` | Informações completas da doença |
| `GET` | `/doencas/{doenca_id}/produtos` | Defensivos indicados para a doença |

---

## Dataset

O dataset utilizado é o **Makerere Passion Fruit Disease Detection**, disponível publicamente no Roboflow com licença **CC BY 4.0**.

**As imagens não estão incluídas neste repositório.** Para obtê-las:

1. Acesse: [https://universe.roboflow.com/wassim-henia/makerere-passion-fruit-disease-detection/dataset/1](https://universe.roboflow.com/wassim-henia/makerere-passion-fruit-disease-detection/dataset/1)
2. Crie uma conta gratuita no Roboflow
3. Clique em **Download** e escolha o formato **YOLOv11**
4. Extraia o conteúdo na pasta `data/` do projeto, respeitando a estrutura:

```
data/
├── train/
│   ├── images/
│   └── labels/
├── valid/
│   ├── images/
│   └── labels/
├── test/
│   ├── images/
│   └── labels/
└── data.yaml
```

Alternativamente, usando a API do Roboflow (requer criar um `.env` com sua chave):

```bash
# Instale o cliente
pip install roboflow

# No Python
from roboflow import Roboflow
rf = Roboflow(api_key="SUA_API_KEY")
project = rf.workspace("wassim-henia").project("makerere-passion-fruit-disease-detection")
dataset = project.version(1).download("yolov11", location="data/")
```

---

## Pré-requisitos

- Python 3.10+
- NVIDIA GPU com CUDA (recomendado para treinamento; CPU funciona para inferência)
- NVIDIA Drivers atualizados

---

## Instalação e Configuração

### 1. Clonar o repositório

```bash
git clone https://github.com/Mafe519/AgroPredict.git
cd AgroPredict
```

### 2. Criar e ativar ambiente virtual

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux / macOS
source venv/bin/activate
```

### 3. Instalar dependências do backend

```bash
pip install -r requirements.txt
```

### 4. Verificar GPU (opcional)

```bash
python check_gpu.py
```

### 5. Configurar variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto:

```
ROBOFLOW_API_KEY=sua_chave_aqui
```

---

## Como Rodar

### Backend (API FastAPI)

```bash
uvicorn src.api.api:app --reload --host 0.0.0.0 --port 8000
```

A API estará disponível em `http://localhost:8000`.  
Documentação interativa (Swagger): `http://localhost:8000/docs`

> **Importante:** o backend espera o modelo treinado em `runs/train_passion_fruit-3/weights/best.pt`. Treine o modelo antes de rodar a API, ou ajuste o caminho em `src/api/api.py`.

### App Mobile (Desktop para desenvolvimento)

```bash
# Instalar dependências do app
pip install -r app/requirements_app.txt

# Rodar na área de trabalho
python app/main.py
```

### Compilar para Android

Requer Linux ou WSL com o Buildozer instalado:

```bash
cd app
buildozer android debug
```

---

## Treinamento do Modelo

Certifique-se de ter o dataset na pasta `data/` antes de treinar.

### Treinamento padrão (v1)

```bash
python src/models/train.py
```

### Treinamento otimizado (v2 — recomendado)

```bash
python src/models/train_v2.py
```

Configurações do treinamento v2:
- Modelo base: `yolo11n.pt`
- Epochs: 100 | Batch: 4 | Imagem: 640×640
- Augmentations: HSV, rotação, flip, Mosaic, MixUp, Copy-Paste
- Scheduler: Cosine LR decay | Label Smoothing: 0.1

Os resultados são salvos em `runs/train_maracuja_v2/`:
- `weights/best.pt` — melhor modelo (use este na API)
- `results.png` — curvas de loss e mAP
- `confusion_matrix.png` — matriz de confusão

### Resultados do melhor treinamento (baseline)

| Métrica | Valor |
|---------|-------|
| Precision | ~0.97 |
| Recall | ~0.83 |
| mAP@50 | **~0.899** |
| mAP@50-95 | ~0.730 |

---

## Stack Tecnológica

| Camada | Tecnologia |
|--------|-----------|
| App Mobile | KivyMD 2.x (Python) |
| Backend | FastAPI + Uvicorn |
| IA / Visão Computacional | Ultralytics YOLO11 |
| Banco de dados | SQLite |
| Geração de PDF | ReportLab |
| Comunicação App↔API | httpx |
| Compilação Android | Buildozer |

---

## Referências

- [Ultralytics YOLO11 Documentation](https://docs.ultralytics.com/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [KivyMD Documentation](https://kivymd.readthedocs.io/)
- [Dataset — Makerere Passion Fruit (Roboflow)](https://universe.roboflow.com/wassim-henia/makerere-passion-fruit-disease-detection/dataset/1)

---

## Licença

Dataset utilizado sob licença **CC BY 4.0**.  
Código do projeto desenvolvido como material acadêmico para Trabalho de Conclusão de Curso.
