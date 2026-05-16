import nltk
from nltk.tokenize import word_tokenize, sent_tokenize

nltk.download('punkt')
nltk.download('punkt_tab')

texto_exemplo = (
    "Ao verme que primeiro roeu as frias carnes do meu cadáver, dedico como saudosa lembrança estas memórias póstumas."
    "Se a única coisa de que o homem terá certeza é a morte; a única certeza do brasileiro é o carnaval no próximo ano."
)

print("================ TEXTO ORIGINAL ================")
print(texto_exemplo)
print("================================================\n")

sentencas = sent_tokenize(texto_exemplo, language='portuguese')
print(f"--- Sentenças Detectadas ({len(sentencas)}) ---")
for i, sentenca in enumerate(sentencas, 1):
    print(f"Sentença {i}: {sentenca}")

print("\n" + "-"*50 + "\n")

palavras = word_tokenize(texto_exemplo, language='portuguese')
print(f"--- Palavras/Tokens Detectados ({len(palavras)}) ---")
print(palavras)