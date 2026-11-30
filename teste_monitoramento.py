
import socket

HOST = "10.13.123.0"
PORT = 54321
ESTACOES_VALIDAS = ("001", "002", "003")


def receber_registro(cliente, buffer):
    """Recebe os dados até encontrar um registro completo."""
    while b"\r\n" not in buffer:
        dados = cliente.recv(1024)

        if not dados:
            return None, buffer

        buffer += dados

    # Separa o primeiro registro completo e guarda o restante dos dados.
    registro_bytes, buffer = buffer.split(b"\r\n", 1)
    registro = registro_bytes.decode("utf-8", errors="replace")

    return registro, buffer


def selecionar_estacao():
    """Mostra as estações disponíveis e permite escolher uma delas."""
    print("=" * 45)
    print("SISTEMA DE MONITORAMENTO AMBIENTAL")
    print("=" * 45)

    while True:
        estacao = input(
            "\nSelecione uma estação (001, 002 ou 003): "
        ).strip()

        if estacao in ESTACOES_VALIDAS:
            return estacao

        print("Estação inválida. Escolha 001, 002 ou 003.")


def interpretar_registro(registro, ciclo_atual, estacao_selecionada):
    """Lê os registros recebidos e mostra os dados de cada ciclo completo."""
    campos = registro.split(";")
    tipo = campos[0]

    if tipo == "220":
        print("\nIniciando monitoramento...")
        print("Resposta do servidor:", registro)

    elif tipo == "211":
        print("Resposta do servidor:", registro)

    elif tipo == "BEGIN" and len(campos) >= 3:
        # Começa a guardar os dados quando o ciclo é da estação selecionada.
        if campos[1] == estacao_selecionada:
            return {
                "estacao": campos[1],
                "ciclo": campos[2],
                "nome": None,
                "temperatura": None,
                "unidade_temperatura": None,
                "umidade": None,
                "unidade_umidade": None,
                "pressao": None,
                "unidade_pressao": None
            }

        return None

    elif ciclo_atual is not None:

        if tipo == "INFO" and len(campos) >= 3:
            if campos[1] == ciclo_atual["estacao"]:
                ciclo_atual["nome"] = campos[2]

        elif tipo == "TEMP" and len(campos) >= 3:
            ciclo_atual["temperatura"] = float(campos[1])
            ciclo_atual["unidade_temperatura"] = campos[2]

        elif tipo == "HUM" and len(campos) >= 3:
            ciclo_atual["umidade"] = float(campos[1])
            ciclo_atual["unidade_umidade"] = campos[2]

        elif tipo == "PRESS" and len(campos) >= 3:
            ciclo_atual["pressao"] = float(campos[1])
            ciclo_atual["unidade_pressao"] = campos[2]

        elif tipo == "END" and len(campos) >= 3:
            # Confere se o registro END corresponde ao ciclo que foi iniciado.
            mesmo_ciclo = (
                campos[1] == ciclo_atual["estacao"]
                and campos[2] == ciclo_atual["ciclo"]
            )

            if mesmo_ciclo:
                campos_obrigatorios = [
                    "nome",
                    "temperatura",
                    "unidade_temperatura",
                    "umidade",
                    "unidade_umidade",
                    "pressao",
                    "unidade_pressao"
                ]

                # Verifica se todas as informações necessárias foram recebidas.
                completo = all(
                    ciclo_atual[campo] is not None
                    for campo in campos_obrigatorios
                )

                if completo:
                    print("\n" + "-" * 43)
                    print(
                        f" ESTACAO {ciclo_atual['estacao']} - "
                        f"{ciclo_atual['nome']}"
                    )
                    print("-" * 43)
                    print(f" Ciclo: {ciclo_atual['ciclo']}")
                    print()
                    print(
                        f" Temperatura : "
                        f"{ciclo_atual['temperatura']} "
                        f"{ciclo_atual['unidade_temperatura']}"
                    )
                    print(
                        f" Umidade     : "
                        f"{ciclo_atual['umidade']} "
                        f"{ciclo_atual['unidade_umidade']}"
                    )
                    print(
                        f" Pressão     : "
                        f"{ciclo_atual['pressao']} "
                        f"{ciclo_atual['unidade_pressao']}"
                    )
                    print("-" * 43)
                    print("Aguardando novas medições...\n")

                else:
                    print(
                        "Ciclo incompleto descartado:",
                        ciclo_atual["ciclo"]
                    )

                return None

    return ciclo_atual


try:
    estacao_selecionada = selecionar_estacao()

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as cliente:
        cliente.connect((HOST, PORT))
        print("\nConectado ao servidor TCP.")

        buffer = b""

        # 1. Aguarda a primeira mensagem enviada pelo servidor.
        registro, buffer = receber_registro(cliente, buffer)

        if registro is None:
            raise ConnectionError("Conexão encerrada pelo servidor.")

        print("Mensagem inicial:", registro)

        # 2. Pede ao servidor a lista de estações disponíveis.
        cliente.sendall(b"LIST\r\n")
        registro, buffer = receber_registro(cliente, buffer)

        if registro is None:
            raise ConnectionError("Servidor encerrou a conexão.")

        print("Estações disponíveis:", registro)

        # 3. Envia o pedido de monitoramento para a estação escolhida.
        comando = f"STREAM;{estacao_selecionada}\r\n"
        cliente.sendall(comando.encode("utf-8"))

        print(
            f"Estação selecionada: {estacao_selecionada}"
        )

        ciclo_atual = None

        # 4. Continua recebendo os registros e tratando cada mensagem.
        while True:
            registro, buffer = receber_registro(cliente, buffer)

            if registro is None:
                print("O servidor encerrou a conexão.")
                break

            if registro:
                ciclo_atual = interpretar_registro(
                    registro,
                    ciclo_atual,
                    estacao_selecionada
                )

except KeyboardInterrupt:
    print("\nMonitoramento interrompido pelo usuário.")

except (ConnectionError, OSError) as erro:
    print("Erro na conexão:", erro)

except ValueError as erro:
    print("Erro ao interpretar um valor numérico:", erro)

finally:
    print("\nCliente encerrado.")
