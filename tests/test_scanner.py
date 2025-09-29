from port_scanner.scanner import parse_ports

def test_parse_single_port():
    assert parse_ports('22') == [22]

def test_parse_range():
    assert parse_ports('20-22') == [20,21,22]

def test_parse_mixed():
    assert parse_ports('22,80,100-101') == [22,80,100,101]
