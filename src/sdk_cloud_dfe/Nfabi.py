from .Base import Base, ConfigBase

class Nfabi(Base):

    def __init__(self, params: ConfigBase) -> None:
        super().__init__(params)

    def status(self) -> any:
        return self.client.send("GET", "/nfabi/status")

    def cria(self, payload: any) -> any:
        return self.client.send("POST", "/nfabi", payload)
    
    def consulta(self, payload: any) -> any:
        key = Base.check_key(payload)
        return self.client.send("GET", f"/nfabi/{key}")
    
    def cancela(self, payload: any) -> any:
        return self.client.send("POST", "/nfabi/cancela", payload)
    
    def substitui(self, payload: any) -> any:
        return self.client.send("POST", "/nfabi/substitui", payload)
    
    def parcela(self, payload: any) -> any:
        return self.client.send("POST", "/nfabi/parcela", payload)
    
    def desfazimento(self, payload: any) -> any:
        return self.client.send("POST", "/nfabi/desfazimento", payload)
    
    def busca(self, payload: any) -> any:
        return self.client.send("POST", "/nfabi/busca", payload)
    
    def pdf(self, payload: any) -> any:
        key = Base.check_key(payload)
        return self.client.send("GET", f"/nfabi/pdf/{key}")
    
    def preview(self, payload: any) -> any:
        return self.client.send("POST", "/nfabi/preview", payload)
    
    def backup(self, payload: any) -> any:
        return self.client.send("POST", "/nfabi/backup", payload)
    
    def importa(self, payload: any) -> any:
        return self.client.send("POST", "/nfabi/importa", payload)