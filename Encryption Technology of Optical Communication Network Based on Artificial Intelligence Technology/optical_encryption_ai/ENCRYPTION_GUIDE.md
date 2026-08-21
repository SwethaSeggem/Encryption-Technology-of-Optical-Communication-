# Encryption & Decryption Workflow Guide

## ✅ Complete Workflow

### Step 1: Generate an Encryption Key
1. Go to **Dashboard** → Click **"Generate Key"**
2. Select a key type:
   - **Digital Random Sequence**: Pure random bits
   - **Chaotic Phase Modulation**: Logistic map-based
   - **AI Enhanced Chaotic**: Hybrid approach
3. Click **"🚀 Generate AI Key"**
4. Key is saved and marked as **Active**

### Step 2: Encrypt Your Data
1. Go to **Dashboard** or click **"Encrypt"** in navigation
2. Enter your sensitive message in the text area
   - Example: `"Hello World! This is secret data"`
3. Click **"🔒 Encrypt Data"**
4. System will:
   - Find your active key
   - XOR encrypt your message with the key
   - Base64 encode the result
   - Save a log of the encryption

**Output Screen Shows:**
- ✅ Original Data (what you entered)
- ✅ Encrypted Data (Base64 format)
- ✅ Key Used (which key encrypted it)
- **Copy Encrypted Data button** - Click to copy to clipboard

### Step 3: Decrypt Your Data
1. Go to **Dashboard** or click **"Decrypt"** in navigation
2. **Paste Encrypted Data:**
   - Copy the encrypted data from Step 2
   - Paste it into the text area
   - **Note:** The system handles whitespace/line breaks automatically
3. **Select Decryption Key:**
   - Choose the **SAME key** used for encryption
   - Must be the exact same key for successful decryption
4. Click **"🔓 Decrypt Now"**
5. System will:
   - Clean up Base64 data (remove whitespace)
   - Decode from Base64
   - XOR with the key to reverse encryption
   - Display original plaintext

**Output Screen Shows:**
- ✅ Decrypted Data (original message recovered)
- ✅ Key Used (for audit trail)
- ✅ Timestamp

---

## 🔑 Key Points to Remember

### ✅ For Successful Decryption:
1. **Use the SAME key** - Must match exactly
2. **Copy complete encrypted data** - Get full Base64 string
3. **Data must be Base64** - This is the output format
4. **Whitespace is handled** - Newlines/spaces are removed automatically
5. **Key must be active** - Expired keys won't work

### ❌ Common Issues & Fixes:

| Error | Cause | Solution |
|-------|-------|----------|
| "Invalid Base64 or corrupted data" | Incomplete/corrupted data pasted | Recopy encrypted data completely |
| "You don't have permission" | Using someone else's key | Select YOUR key only |
| Decryption doesn't match | Using wrong key | Use the EXACT same key used for encryption |
| Nothing showing | Form not submitted | Click "🔓 Decrypt Now" button |

---

## 🔄 Test the Full Cycle

### Quick Test:
1. **Generate Key** → Note the Key ID
2. **Encrypt** → Type "TEST MESSAGE"
3. **Copy encrypted output**
4. **Decrypt** → Paste encrypted data → Select same key
5. **Should see:** "TEST MESSAGE" recovered

---

## 📊 Monitoring & Logs

- All encryption/decryption activities are logged
- View logs in **Monitoring** dashboard
- Search by status: `encrypted`, `decrypted`, `failed`
- Logs include: original data, encrypted data, key used, timestamp

---

## 🛡️ Security Notes

- ✅ XOR encryption reverses with exactly matching key
- ✅ Keys are user-specific (you can't decrypt others' data)
- ✅ All activity logged for audit trail
- ✅ Base64 encoding is for display/transmission only
- ⚠️ Store keys securely - losing key = can't decrypt

---

## 📍 Page Navigation

- **Dashboard**: Overview, quick access to all features
- **Generate Key**: Create new encryption keys
- **Encrypt**: Secure your messages
- **Decrypt**: Recover original messages
- **My Keys**: Manage all your keys
- **Monitoring**: View encryption/decryption logs
- **Reports**: Analytics and statistics

---

## 💡 Tips

1. **Copy Button**: Use "Copy Encrypted Data" button instead of manual copy
2. **Multiple Keys**: You can have multiple active keys
3. **Audit Trail**: All operations are logged automatically
4. **Whitespace**: System auto-cleans Base64 strings

