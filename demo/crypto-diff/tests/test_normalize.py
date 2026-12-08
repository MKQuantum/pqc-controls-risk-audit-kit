from cbom_diff.normalize import parse_algorithm as P, compare_algorithms as C, parse_version, clean_declared


def test_parse_declared_strings():
    assert P("ECDSA-P256 (internal CA)").label == "ECDSA-P256"
    assert P("ssh-rsa host key (RSA-2048)").label == "RSA-2048"
    assert P("X25519MLKEM768 (pilot, classical fallback)").cls == "hybrid"
    assert P("mlkem768x25519-sha256 (hybrid SSH KEX)").cls == "hybrid"
    assert P("curve25519-sha256").label == "X25519" and P("curve25519-sha256").qvuln
    assert P("ECDHE-P256").label == "ECDH-P256"
    assert P("AES-256-GCM (KMS envelope)").bits == 256 and P("AES-256 (TDE)").cls == "symmetric"
    assert P("ML-DSA-65").cls == "pqc" and P("ML-DSA-65").qvuln is False


def test_observed_with_params():
    assert P("RSA", param="3072").bits == 3072
    assert P("ECDSA", curve="secp256r1").label == "ECDSA-P256"
    assert P("SHA1withRSA", param="1024").weak


def test_weak_flags():
    assert P("RSA-1024").weak and not P("RSA-2048").weak
    assert P("SHA1withRSA-2048").weak  # SHA-1 signature is weak regardless of modulus


def test_compare():
    assert C(P("RSA-3072"), P("RSA-2048"))[0] == "weaker"
    assert C(P("RSA-2048"), P("RSA-3072"))[0] == "stronger"
    assert C(P("X25519MLKEM768"), P("ECDHE-P256"))[0] == "weaker"
    assert C(P("ECDHE-P256"), P("X25519MLKEM768"))[0] == "stronger"
    assert C(P("ECDHE-P256"), P("X25519"))[0] == "different"
    assert C(P("ECDSA-P256"), P("RSA-2048"))[0] == "different"
    assert C(P("RSA-2048"), P("RSA-2048"))[0] == "same"
    assert C(P("AES-256-GCM"), P("AES-128-GCM"))[0] == "weaker"
    assert C(P("???"), P("RSA-2048"))[0] == "unparseable"


def test_versions():
    assert parse_version("TLS1.3") == ("tls", 1.3) and parse_version("1.2") == ("tls", 1.2)
    assert parse_version("SSH-2") == ("ssh", 2.0)
    from cbom_diff.normalize import observed_version
    assert observed_version("ssh", "2.0") == ("ssh", 2.0) and observed_version("tls", "1.3") == ("tls", 1.3)


def test_clean_declared():
    assert clean_declared("n/a") is None and clean_declared("probe (offers all groups)") is None
    assert clean_declared("RSA-2048") == "RSA-2048"


def test_weak_reasons_combine():
    a = P("SHA1withRSA-1024")
    assert a.weak and "SHA-1" in a.weak_reason and "modulus" in a.weak_reason
