Este repositório contém a implementação prática de duas técnicas estudadas na disciplina de Inteligência Artificial: **Tokenização** (Processamento de Linguagem Natural) e o **Filtro da Mediana** (Visão Computacional).

O projeto está organizado da seguinte forma:

* `pln.py`: Script em Python responsável pela tokenização de strings (frases e palavras).
* `visao.py`: Script em Python que simula o ruído "sal e pimenta" em uma imagem e aplica o Filtro da Mediana para restauração.
* `resultado_1_original.jpg`: Imagem base utilizada no processamento de visão computacional.
* `resultado_2_com_ruido.jpg`: Imagem com a inserção artificial de ruído.
* `resultado_3_filtrada.jpg`: Resultado final após a aplicação do Filtro da Mediana.

Antes de executar os scripts, certifique-se de ter o Python instalado em sua máquina e instale as dependências necessárias utilizando o terminal:

```bash
pip install nltk opencv-python numpy