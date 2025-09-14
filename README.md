# Gerando legendas de vídeos para vídeos de youtube

O objetivo deste repositório é desenvolver uma aplicação com Whisper, BentoML, capaz de realizar:
* Transcrição de áudio via youtube;
* Tradução de texto;
* Criação de legenda automática para vídeos de youtube.

Tudo isso utilizando integração com Google Drive e outras APIs para automação do processo de criação de legendas.

Ao menos por enquanto, só está disponível o ambiente de experimentação para geração de transcrições de áudio, contemplando:
* Download de base dados a partir de um arquivo de configuração (json);
* Transcrição de toda base de dados;
* Avaliação de transcrições.