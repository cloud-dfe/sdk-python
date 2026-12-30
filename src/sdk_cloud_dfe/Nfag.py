from .Base import Base, ConfigBase

class Nfag(Base):

    def __init__(self, params: ConfigBase) -> None:
        super().__init__(params)

    def status(self) -> any:
        return self.client.send("GET", "/nfag/status")

    def cria(self, payload: any) -> any:
        return self.client.send("POST", "/nfag", payload)
    
    def consulta(self, payload: any) -> any:
        key = Base.check_key(payload)
        return self.client.send("GET", f"/nfag/{key}")
    
    def cancela(self, payload: any) -> any:
        return self.client.send("POST", "/nfag/cancela", payload)
    
    def substitui(self, payload: any) -> any:
        return self.client.send("POST", "/nfag/substitui", payload)
    
    def busca(self, payload: any) -> any:
        return self.client.send("POST", "/nfag/busca", payload)
    
    def pdf(self, payload: any) -> any:
        key = Base.check_key(payload)
        return self.client.send("GET", f"/nfag/pdf/{key}")
    
    def preview(self, payload: any) -> any:
        return self.client.send("POST", "/nfag/preview", payload)
    
    def backup(self, payload: any) -> any:
        return self.client.send("POST", "/nfag/backup", payload)
    
    def importa(self, payload: any) -> any:
        return self.client.send("POST", "/nfag/importa", payload)