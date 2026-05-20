# sysmonitorRpi 📊

Um script Python leve e eficiente desenvolvido para monitorar o status do sistema em um **Raspberry Pi 3** rodando **Alpine Linux**. Ele fornece informações em tempo real sobre o sistema operacional, uso de CPU, consumo de memória RAM e a temperatura do processador.

Este script é ideal para ser executado ao iniciar uma sessão SSH (como um *Welcome Banner* ou *MOTD* personalizado) para que você tenha um resumo instantâneo da saúde do seu dispositivo assim que se conectar.

---

## 🚀 Funcionalidades

- 💻 **Informações Gerais do Sistema**: SO, Versão, Arquitetura, Hostname, Usuário Atual e IP da máquina.
- 🧠 **Monitoramento de CPU**: Percentual de uso atual do processador.
- 💾 **Status da Memória RAM**: Total, Usada, Livre e Porcentagem de uso em formato amigável (GB).
- 🌡️ **Temperatura do Dispositivo**: Leitura direta do sensor térmico da CPU da placa (`/sys/class/thermal`).

---

## 🛠️ Pré-requisitos & Instalação no Alpine Linux

O Alpine Linux é conhecido por sua leveza e segurança. Por padrão, ele usa a biblioteca C `musl` em vez da `glibc`. Para instalar pacotes Python com dependências em C (como o `psutil`), a melhor prática no Alpine é utilizar o gerenciador de pacotes do próprio sistema (`apk`), o que evita a necessidade de compilação demorada de código-fonte no Raspberry Pi.

### 1. Preparar o Sistema e Instalar Dependências

Conecte-se ao seu Raspberry Pi 3 via SSH e execute os comandos abaixo para garantir que o repositório `community` esteja ativado e instalar o Python 3 junto com as bibliotecas necessárias:

```bash
# Atualize a lista de pacotes
sudo apk update

# Instale o Python 3, gerenciador de pacotes pip e dependências de sistema
sudo apk add python3 py3-pip

# Instale o psutil diretamente via apk (altamente recomendado no Alpine)
sudo apk add py3-psutil
```

> [!NOTE]
> Instalar o `psutil` via `apk add py3-psutil` é muito mais rápido e estável no Alpine Linux do que compilar usando `pip install psutil`, pois evita a necessidade de instalar ferramentas de compilação pesadas como `gcc`, `make` e `python3-dev`.

### 2. Clonar ou Baixar o Projeto

Navegue até a pasta de sua preferência no Raspberry Pi e baixe o script:

```bash
mkdir -p ~/Projetos
cd ~/Projetos
# Se você já clonou o repositório, basta entrar na pasta:
cd sysmonitorRpi
```

---

## 🏃 Como Executar

Para rodar o monitorador de sistema manualmente, basta executar o seguinte comando:

```bash
python3 sysmonitor.py
```

### Exemplo de Saída Esperada:

```text
===Olá, Ygor! Bem vindo ao Raspberry Pi.===

===Informações do Sistema===

Sistema Operacional: Linux
Versão do Sistema: 6.6.y-alpine
Arquitetura: aarch64
Hostname: alpine-rpi
Usuário Atual: ygor
IP: 192.168.1.15

===CPU===

Uso da CPU: 12.5%

===Memória RAM===

Total: 0.92 GB
Usada: 0.24 GB
Livre: 0.68 GB
Uso: 26.1%

===Temperatura do Dispositivo===

Temperatura da CPU: 43.8ºC
```

---

## 💡 Dica de Ouro: Executar no Login (Boas-vindas do SSH)

Para transformar este script em uma tela de boas-vindas automática toda vez que você se conectar ao Raspberry Pi via SSH:

### Para o Shell padrão (Ash ou Bash)

1. Abra o arquivo `.profile` ou `.bashrc` do seu usuário:
   ```bash
   nano ~/.profile
   ```

2. Adicione a seguinte linha no final do arquivo:
   ```bash
   # Executa o script de monitoramento no login
   python3 ~/Projetos/sysmonitorRpi/sysmonitor.py
   ```

3. Salve o arquivo (`Ctrl+O`, `Enter`) e saia (`Ctrl+X`).

Na próxima vez que você fizer login no seu Raspberry Pi, você será recebido com o sumário completo de status do sistema!

---

## 🛡️ Licença

Este projeto é de uso livre para monitoramento pessoal e desenvolvimento. Sinta-se à vontade para modificar e adaptar para as suas necessidades!
