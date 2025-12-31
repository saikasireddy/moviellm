# GitHub Setup Guide

## Create GitHub Personal Access Token

GitHub requires a Personal Access Token (PAT) instead of password for Git operations.

### Step 1: Create the Token

1. **Go to GitHub Settings**
   - Visit: https://github.com/settings/tokens
   - Or: GitHub → Settings (top right) → Developer settings → Personal access tokens → Tokens (classic)

2. **Click "Generate new token"**
   - Select "Generate new token (classic)"

3. **Configure the token:**
   - **Note**: `moviellm-repo-access`
   - **Expiration**: 90 days (or "No expiration" if you prefer)
   - **Select scopes** (permissions):
     - ✅ `repo` (Full control of private repositories)
       - This includes all sub-permissions
     - That's all you need for basic push/pull

4. **Generate token**
   - Click "Generate token" at the bottom
   - **IMPORTANT**: Copy the token immediately - you won't see it again!
   - It looks like: `ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx`

### Step 2: Save the Token Securely

**Option A: Save to a file (temporary):**
```bash
# Save to a file (add to .gitignore!)
echo "ghp_your_token_here" > .github-token
chmod 600 .github-token
```

**Option B: macOS Keychain (recommended):**
Git will automatically prompt and save to Keychain on first push.

**Option C: Environment variable:**
```bash
export GITHUB_TOKEN="ghp_your_token_here"
```

### Step 3: Configure Git

```bash
# Set your git identity (if not already set)
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"

# Verify
git config --global --list
```

### Step 4: Initialize Repository

```bash
# Initialize git (if not already done)
git init

# Add remote repository
git remote add origin https://github.com/saikasireddy/moviellm.git

# Verify remote
git remote -v
```

### Step 5: First Commit and Push

```bash
# Stage all files
git add .

# Check what will be committed (verify large files are ignored)
git status

# Create first commit
git commit -m "Initial commit: MovieLLM with Cursor integration

- Llama 3.1 8B base model deployed via Ollama
- Cursor IDE integration via Flask proxy and ngrok
- Complete documentation and helper scripts
- Local testing tools
- Training scripts for fine-tuning (optional)
"

# Push to GitHub (will prompt for token)
git push -u origin main
```

### Step 6: Authenticate with Token

When prompted:
```
Username: saikasireddy
Password: ghp_your_token_here
```

**Important**: Use the TOKEN as the password, not your GitHub password!

## Alternative: Use HTTPS with Token in URL

```bash
# Method 1: Include token in remote URL (less secure, visible in history)
git remote set-url origin https://ghp_your_token_here@github.com/saikasireddy/moviellm.git

# Then push
git push -u origin main
```

**Warning**: This stores the token in `.git/config` in plain text. Only use for private machines.

## Alternative: Use SSH Instead of HTTPS

If you have SSH keys set up with GitHub:

```bash
# Remove HTTPS remote
git remote remove origin

# Add SSH remote
git remote add origin git@github.com:saikasireddy/moviellm.git

# Push
git push -u origin main
```

**Pros**: No token needed, more secure
**Cons**: Requires SSH key setup

## Verify Everything Worked

```bash
# Check remote status
git remote -v

# Check branch
git branch -a

# Verify push succeeded
# Visit: https://github.com/saikasireddy/moviellm
```

## Common Issues

### "Authentication failed"
- **Cause**: Wrong token or token expired
- **Fix**: Generate new token and try again

### "Permission denied"
- **Cause**: Token doesn't have `repo` scope
- **Fix**: Generate new token with correct permissions

### "Large files detected"
- **Cause**: `.gitignore` not working or committed before
- **Fix**: Remove from git cache:
  ```bash
  git rm --cached llama-3.1-8b-instruct.Q4_K_M.gguf
  git commit -m "Remove large model file"
  ```

### "Repository not found"
- **Cause**: Wrong URL or no access
- **Fix**: Verify repository exists at https://github.com/saikasireddy/moviellm

## Repository Size Check

Before pushing, verify size:

```bash
# Check what will be pushed
git ls-files | xargs du -sh 2>/dev/null | sort -h | tail -20

# Should be < 100 MB total (excluding .gguf files)
```

## Token Security Best Practices

1. **Never commit tokens to Git**
   - Add `.github-token` to `.gitignore` if you save it

2. **Set expiration**
   - 90 days is good for active development

3. **Minimal permissions**
   - Only `repo` scope needed for this project

4. **Rotate regularly**
   - Generate new token every few months

5. **Revoke if compromised**
   - GitHub Settings → Tokens → Delete

## Update .gitignore for Token

Add to `.gitignore`:
```
# GitHub token (never commit!)
.github-token
*.token
```

## Complete Push Workflow

```bash
# 1. Create token on GitHub
# 2. Save token securely
echo "ghp_your_token_here" > .github-token

# 3. Stage and commit
git add .
git status  # Verify .gguf files are NOT staged
git commit -m "Initial commit"

# 4. Push (will prompt for credentials)
git push -u origin main

# 5. Enter credentials when prompted:
#    Username: saikasireddy
#    Password: ghp_your_token_here (paste the token)

# 6. Verify on GitHub
# Visit: https://github.com/saikasireddy/moviellm
```

## After First Push

Subsequent pushes are easier:

```bash
# Make changes
git add .
git commit -m "Your commit message"
git push

# Token is cached, no re-authentication needed
```

## Repository Settings

After pushing, configure repository settings on GitHub:

1. **Add description**: "AI Movie Plot Generator with Cursor IDE integration"
2. **Add topics**: `llama`, `ollama`, `ai`, `movie-plots`, `cursor-ide`
3. **Add README preview**: Will show automatically
4. **Enable issues**: For bug reports
5. **Add license**: MIT or appropriate license

## Next Steps

After successful push:

1. ✅ Verify repository at https://github.com/saikasireddy/moviellm
2. ✅ Check README displays correctly
3. ✅ Verify docs/ and scripts/ are visible
4. ✅ Confirm .gguf files are NOT in repository
5. ✅ Add repository description and topics
6. ✅ Share with others!

## Token for CI/CD (Advanced)

If you plan to use GitHub Actions or CI/CD:

1. Create separate token with workflow permissions
2. Add as repository secret
3. Use in workflows: `${{ secrets.GITHUB_TOKEN }}`
