"""Request message used by the File.Get unit tests."""


class GetRequest:
    def __init__(self, remote_file=None):
        self.remote_file = remote_file
