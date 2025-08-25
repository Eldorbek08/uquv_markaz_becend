def mask_phone_number(phone: str) -> str:
    if not phone:
        return ""
    digits = ''.join([c for c in phone if c.isdigit()])
    if len(digits) < 7:
        return phone
    return digits[:4] + "***" + digits[-2:]
