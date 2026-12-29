from sdk_cloud_dfe import Nfag, ConfigBase

try:
    config = ConfigBase(
        ambiente=2, # 1 - produção / 2 - homologação
        token="eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJlbXAiOiJ0b2tlbl9leGVtcGxvIiwidXNyIjoidGsiLCJ0cCI6InRrIn0.Tva_viCMCeG3nkRYmi_RcJ6BtSzui60kdzIsuq5X-sQ",
        timeout=60,
        port=443
    )

    nfag = Nfag(config)

    payload = {
        "chave": "41261210944071000104750010000001231012345671",
        "justificativa": "teste de cancelamento"
    }

    resp = nfag.cancela(payload)

    print(resp)

except Exception as error:
    print("Ocorreu um erro", error)