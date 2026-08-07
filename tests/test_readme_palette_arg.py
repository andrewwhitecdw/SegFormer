def test_palette_argument_spelling():
    """The image_demo.py argument is --palette, not --palette-thr."""
    with open('README.md') as f:
        content = f.read()
    assert '--palette-thr' not in content, (
        "README contains typo '--palette-thr'; expected '--palette'"
    )
