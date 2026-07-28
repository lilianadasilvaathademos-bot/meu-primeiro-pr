from saudacao import saudacao


def test_saudacao_inclui_o_nome():
    assert "mundo" in saudacao("mundo")


def test_saudacao_tem_a_mensagem_de_boas_vindas():
    assert "Bem-vindo" in saudacao("mundo")
