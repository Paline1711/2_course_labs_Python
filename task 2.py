import re
def analyze_log(log_text):
# Нахождение все IPv4 адреса
    ipv4_pattern = r'\b(?:\d{1,3}\.){3}\d{1,3}\b'
    ip_addresses = re.findall(ipv4_pattern, log_text)

# Нахождение всех временных меток
    timestamp_pattern = r'\b\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}\b'
    timestamps = re.findall(timestamp_pattern, log_text)

# Нахождение всех сдов в UPPERCASE (длиной более 2 символов)
    uppercase_pattern = r'\b[A-Z]{2,}\b'
    uppercase_words = re.findall(uppercase_pattern, log_text)

# Замена email-адреса на [EMAIL PROTECTED]
    email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    protected_text = re.sub(email_pattern, '[EMAIL PROTECTED]', log_text)

    return {
        'ip_addresses': ip_addresses,
        'timestamps': timestamps,
        'uppercase_words': uppercase_words,
        'protected_text': protected_text
    }


# Вызов функции с придуманным логом
log_data = """
2023-05-15 10:30:45 [INFO] User ADMIN logged in from 192.168.1.1  
2023-05-15 10:31:22 [ERROR] Connection failed to 10.0.0.5  
User john.doe@example.com attempted ADMIN access  
SERVER [WARNING] High CPU usage detected  
Contact support at support@company.org for assistance  
"""
# в качестве лога может быть использована ссылка

result = analyze_log(log_data)

print("IPv4 Addresses:", result['ip_addresses'])
print("Timestamps:", result['timestamps'])
print("UPPERCASE words:", result['uppercase_words'])
print("\nProtected text:")
print(result['protected_text'])
