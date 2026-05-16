import cv2
import numpy as np
import os

def adicionar_ruido_sal_e_pimenta(imagem, proporcao=0.04):
    imagem_ruidosa = imagem.copy()
    
    num_sal = np.ceil(proporcao * imagem.size * 0.5)
    coords_sal = [np.random.randint(0, i - 1, int(num_sal)) for i in imagem.shape[:2]]
    imagem_ruidosa[coords_sal[0], coords_sal[1]] = 255

    num_pimenta = np.ceil(proporcao * imagem.size * 0.5)
    coords_pimenta = [np.random.randint(0, i - 1, int(num_pimenta)) for i in imagem.shape[:2]]
    imagem_ruidosa[coords_pimenta[0], coords_pimenta[1]] = 0
    
    return imagem_ruidosa

caminho_imagem = 'entrada.jpg'

if not os.path.exists(caminho_imagem):
    
    print(f"Aviso: '{caminho_imagem}' não encontrada. Gerando imagem de teste padrão...")
    imagem_original = np.ones((400, 400), dtype=np.uint8) * 150
    cv2.putText(imagem_original, "VISAO", (60, 220), cv2.FONT_HERSHEY_SIMPLEX, 3, 0, 5)
else:
    imagem_original = cv2.imread(caminho_imagem, cv2.IMREAD_GRAYSCALE)

imagem_com_ruido = adicionar_ruido_sal_e_pimenta(imagem_original, proporcao=0.05)

tamanho_kernel = 5
imagem_filtrada = cv2.medianBlur(imagem_com_ruido, tamanho_kernel)

cv2.imwrite('resultado_1_original.jpg', imagem_original)
cv2.imwrite('resultado_2_com_ruido.jpg', imagem_com_ruido)
cv2.imwrite('resultado_3_filtrada.jpg', imagem_filtrada)

print("Processamento de imagem concluído com sucesso!")
print("Arquivos salvos: 'resultado_1_original.jpg', 'resultado_2_com_ruido.jpg' e 'resultado_3_filtrada.jpg'.")