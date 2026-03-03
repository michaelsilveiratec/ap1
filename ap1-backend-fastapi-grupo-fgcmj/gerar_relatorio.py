import subprocess
import sys

print("🔄 Gerando testes e relatório HTML...")

resultado = subprocess.run([
    sys.executable, '-m', 'pytest', 
    'tests/test_unit_models.py', 
    '-v', 
    '--html=relatorio_testes.html', 
    '--self-contained-html'
])

if resultado.returncode == 0:
    print("✅ Relatório HTML gerado: relatorio_testes.html")
    print("📄 Abra o arquivo no navegador para visualizar os resultados.")
else:
    print("❌ Erro ao gerar relatório")
    sys.exit(1)