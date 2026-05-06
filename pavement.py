from paver.easy import task, sh

@task
def install():
    sh("poetry install")
    sh("poetry run playwright install chromium")

@task
def test():
    sh("poetry run behave features/")

@task
def test_local():
    sh("poetry run python salesgenie_local.py")
