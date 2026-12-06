# 构建与维护流程

1. 准备已安装原 MOD 的游戏目录，以及包含 `tl/schinese` 的 DesertStalker 客户端。
2. 重新生成翻译目录：

   ```powershell
   python tools/build_from_game.py `
     --mod "<游戏目录>\game" `
     --tl "<游戏目录>\game\tl\schinese" `
     --out "patch\game\tl\schinese\zz_adangc_mod.rpy" `
     --audit "data\hint_strings.tsv"
   ```

3. 运行仓库校验：

   ```powershell
   python tools\check.py --game desertstalker-0214-adangc-mod-zh
   ```

4. 安装器必须同时验证安装、重复安装和卸载：

   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass -File tools\install.ps1 "<游戏目录>"
   powershell -NoProfile -ExecutionPolicy Bypass -File tools\uninstall.ps1 "<游戏目录>"
   ```

翻译键必须与 MOD 源字符串逐字匹配。MOD 更新后，新增或改写的选项会保持英文，直到重新运行生成器并复核差异。
