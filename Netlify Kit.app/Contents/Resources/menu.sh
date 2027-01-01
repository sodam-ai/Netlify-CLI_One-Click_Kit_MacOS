#!/bin/zsh -f
set -e
cd -- "${0:A:h}"
typeset -U path
path=("$HOME/Library/Application Support/SoDam Netlify/cli/bin" /opt/homebrew/opt/node@24/bin /usr/local/opt/node@24/bin /opt/homebrew/bin /usr/local/bin /usr/bin /bin /usr/sbin /sbin "$HOME/.local/bin" "$HOME/.npm-global/bin" "$HOME/.volta/bin" "$HOME/Library/pnpm" "$HOME/.hermes/node/bin" "$HOME/.bun/bin" "$HOME/.asdf/shims" "$HOME/.local/share/mise/shims" /opt/local/bin /Library/Frameworks/Python.framework/Versions/Current/bin)
for d in "$NVM_BIN" "$PNPM_HOME" "${NPM_CONFIG_PREFIX:-$HOME/.npm-global}/bin" "$HOME"/.nvm/versions/node/v*/bin(N/nOn) "$HOME"/Library/Application\ Support/fnm/node-versions/*/installation/bin(N/nOn); do
  [[ "$d" == /* && -d "$d" ]] && path+=("$d")
done
export PATH
for py in /opt/homebrew/bin/python3 /usr/local/bin/python3 /Library/Frameworks/Python.framework/Versions/Current/bin/python3 /opt/local/bin/python3 /usr/bin/python3; do
  [[ -x "$py" ]] || continue
  if [[ "$py" == /usr/bin/python3 ]] && ! /usr/bin/xcode-select -p >/dev/null 2>&1; then continue; fi
  if "$py" -I -B -c 'import sys; sys.exit(sys.version_info < (3,11))'; then
    exec "$py" -I -B "$PWD/server.py" "${1:-home}"
  fi
done
echo 'Python 3.11 이상이 필요합니다. 설치 후 다시 실행해 주세요.'
read -r 'answer?Python 공식 다운로드 페이지를 열까요? [y/N] '
if [[ "$answer" == [Yy] ]]; then /usr/bin/open https://www.python.org/downloads/macos/; fi
