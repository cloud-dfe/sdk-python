from sdk_cloud_dfe import Nfabi, ConfigBase

try:
    config = ConfigBase(
        ambiente=2, # 1 - produção / 2 - homologação
        token="eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJlbXAiOiJ0b2tlbl9leGVtcGxvIiwidXNyIjoidGsiLCJ0cCI6InRrIn0.Tva_viCMCeG3nkRYmi_RcJ6BtSzui60kdzIsuq5X-sQ",
        timeout=60,
        port=443
    )

    nfabi = Nfabi(config)

    payload = {
        "chave": "41261210944071000104770010000001231012345679",
        "justificativa": "teste de cancelamento"
    }

    resp = nfabi.cancela(payload)

    print(resp)

except Exception as error:
    print("Ocorreu um erro", error)