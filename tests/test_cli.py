from hello_world.cli import main


def test_cli_prints_greeting(capsys):
    exit_code = main(["Codex"])

    captured = capsys.readouterr()
    assert exit_code == 0
    assert captured.out == "Hello, Codex!\n"
