from traitlets.config import get_config

c = get_config()

c.ServerApp.ip = '0.0.0.0'
c.ServerApp.port = 8888
c.ServerApp.root_dir = r'D:\repos\mlsystems\notebooks'
c.ServerApp.open_browser = False
c.ServerApp.token = ''
c.ServerApp.password = ''

