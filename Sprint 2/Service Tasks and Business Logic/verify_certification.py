
# Simulated organic certification registry
CERTIFICATION_REGISTRY = {
    "ORG-001": "VALID",
    "ORG-002": "INVALID"
}


def verify_certification(product):
    certificate = product.get("organicCertificationNumber")

    if not isinstance(certificate, str) or not certificate.strip():
        return {"certificationStatus": "INVALID"}

    certificate = certificate.strip().upper()

    status = CERTIFICATION_REGISTRY.get(certificate, "INVALID")

    return {"certificationStatus": status}


if __name__ == "__main__":
    assert verify_certification({
        "organicCertificationNumber": "ORG-001"
    }) == {"certificationStatus": "VALID"}

    assert verify_certification({
        "organicCertificationNumber": "ORG-002"
    }) == {"certificationStatus": "INVALID"}

    assert verify_certification({
        "organicCertificationNumber": "UNKNOWN"
    }) == {"certificationStatus": "INVALID"}

    assert verify_certification({
        "organicCertificationNumber": ""
    }) == {"certificationStatus": "INVALID"}

    assert verify_certification({}) == {
        "certificationStatus": "INVALID"
    }

    print("All 5 certification tests passed.")
