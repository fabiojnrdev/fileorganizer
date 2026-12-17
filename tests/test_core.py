from organizer.core import desfazer_organizacao, organizar_pasta

CONFIG_TESTE = {
    "categorias": {
        "PDF": [".pdf"],
        "Musicas": [".mp3"],
    },
    "extensoes_ignoradas": [".part"],
    "pasta_outros": "Outros",
}


def test_dry_run_nao_move_arquivos(tmp_path):
    arquivo = tmp_path / "doc.pdf"
    arquivo.write_text("conteudo")

    movimentos = organizar_pasta(tmp_path, CONFIG_TESTE, dry_run=True)

    assert len(movimentos) == 1
    assert arquivo.exists()
    assert not (tmp_path / "PDF").exists()


def test_organizar_e_desfazer(tmp_path):
    pdf = tmp_path / "nota.pdf"
    mp3 = tmp_path / "som.mp3"
    temp = tmp_path / "download.part"
    pdf.write_text("a")
    mp3.write_text("b")
    temp.write_text("c")

    organizar_pasta(tmp_path, CONFIG_TESTE)

    assert (tmp_path / "PDF" / "nota.pdf").exists()
    assert (tmp_path / "Musicas" / "som.mp3").exists()
    assert temp.exists()  # Ignorado

    revertidos = desfazer_organizacao(tmp_path)

    assert revertidos == 2
    assert pdf.exists()
    assert mp3.exists()
    assert not (tmp_path / "PDF").exists()


def test_nao_sobrescreve_duplicados(tmp_path):
    pasta_pdf = tmp_path / "PDF"
    pasta_pdf.mkdir()
    (pasta_pdf / "curriculo.pdf").write_text("antigo")
    (tmp_path / "curriculo.pdf").write_text("novo")

    organizar_pasta(tmp_path, CONFIG_TESTE)

    assert (pasta_pdf / "curriculo.pdf").read_text() == "antigo"
    assert (pasta_pdf / "curriculo (1).pdf").read_text() == "novo"
