import torch

print("=" * 50)
print("VERIFICAÇÃO DE CONFIGURAÇÃO DO PYTORCH")
print("=" * 50)

print(f"PyTorch versão: {torch.__version__}")
print(f"CUDA disponível: {torch.cuda.is_available()}")

if torch.cuda.is_available():
    print(f"Número de GPUs: {torch.cuda.device_count()}")
    for i in range(torch.cuda.device_count()):
        print(f"GPU {i}: {torch.cuda.get_device_name(i)}")
    print(f"GPU padrão: {torch.cuda.current_device()}")
    print(f"Memória CUDA: {torch.cuda.get_device_properties(0).total_memory / 1e9:.2f} GB")
else:
    print("AVISO: CUDA não está disponível. O treinamento será feito na CPU (muito mais lento).")

print("=" * 50)
