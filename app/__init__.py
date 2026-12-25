class Application:
    def __init__(self, name: str) -> None:
        self.name = name
        self.state = "created"
        self.providers: list[str] = []

    def register(self, provider: str) -> None:
        self.providers.append(provider)

    def boot(self) -> None:
        self.state = "booted"

    def shutdown(self) -> None:
        self.state = "stopped"
