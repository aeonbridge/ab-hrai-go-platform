# Sala ao vivo da apresentação

Participação da turma durante a palestra do HRAI-GO: Human-centred Regulatory AI, Governance Observatory. As pessoas entram por QR code, reagem às especificidades, às perguntas "E se?" e às propostas do conselho (Sustento, Contesto, Falta fonte) e escrevem contribuições. O telão mostra o resultado dentro da própria apresentação.

Roda no notebook do apresentador, só com a biblioteca padrão do Python. Não usa Supabase nem o site publicado.

## No dia

1. Na raiz do repositório: `caffeinate -i python3 scripts/ao_vivo/servidor.py --tunel`
2. Abra no notebook o endereço **Telão**. A chave sai da barra de endereço sozinha.
3. Mande o endereço **Moderação** a uma pessoa de confiança, por mensagem privada. Não o projete: ele dá controle da sala.
4. Teste o QR code com o seu celular **fora do Wi-Fi** e deixe o slide 2 projetado enquanto a turma chega.
5. No fim, use **Baixar resumo** na moderação e encerre com Ctrl+C.

O endereço dos celulares muda a cada vez que o túnel abre. Por isso, não imprima o QR code e não reinicie o servidor durante a fala. Se reiniciar com a mesma `--sala`, os votos voltam, mas a turma precisa ler o novo QR code e cada aparelho conta como novo.

Para ensaiar, use outra sala: `--sala ensaio-1`.

## Se algo falhar

| Problema | O que fazer |
|---|---|
| O túnel não abre | Compartilhe a internet do celular com o notebook e rode de novo |
| Sem internet, mas com Wi-Fi comum | `--rede` no lugar de `--tunel`; muitas redes de universidade bloqueiam isso |
| Nada funciona | Abra `../index.html` direto: a apresentação offline não muda e não mostra os slides da sala |

## Slides da sala

- **Entrar** (slide 2): QR code e número de aparelhos.
- **A sua vez** (depois de "O grafo me deu 8 especificidades"): votos nas três candidatas e na matriz renovável.
- **A mesa** (antes do fechamento): até seis contribuições aprovadas, as com mais reações primeiro.

A aba **Agora** do celular acompanha o slide projetado.

## Regras e limites

- Toda contribuição escrita cita a especificidade em que se apoia, porque QN2 e QN3 dependem da QN1.
- Texto só aparece depois de aprovado. "Aprovar tudo sozinho" desliga esse filtro.
- Não se pede nome nem e-mail, e o servidor não grava endereço IP. No modo `--tunel`, o tráfego passa pela Cloudflare.
- Os dados ficam em `runs/ao-vivo/<sala>/`, fora do git. Apague a pasta quando não precisar mais.
- É um voto por aparelho, não por pessoa: quem limpar o navegador vota de novo.
- A turma não é amostra da população e a sala não é consulta pública. O voto não verifica fonte nem registra decisão. Para usar as respostas como dado de pesquisa, verifique antes a exigência de comitê de ética e de consentimento.
- Testada em 14/12/2026 no Chrome, com 60 aparelhos simulados pelo túnel. Não foi testada em iPhone ou Android físicos nem na rede do CIn.
