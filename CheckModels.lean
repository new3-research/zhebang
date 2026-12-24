import Lean
import Zhebang

open Lean

-- 只遍历项目内的定义、定理和投影，避免把共享标准库当成关联。
private partial def dependencies (env : Environment) (decl : Name)
    (seen : NameSet := {}) : NameSet := Id.run do
  if seen.contains decl || !(`Zhebang).isPrefixOf decl then return seen
  let some info := env.find? decl | return seen
  let mut acc := seen.insert decl
  for c in info.type.getUsedConstants do
    acc := dependencies env c acc
  if let some body := info.value? then
    for c in body.getUsedConstants do
      acc := dependencies env c acc
  return acc

run_cmd do
  let env ← getEnv
  let rows := (← IO.FS.readFile "theories/models.tsv").splitOn "\n"
  for line in rows.drop 1 do
    if line.isEmpty then continue
    let [title, decl, proof, _] := line.splitOn "\t" | throwError "格式错误：{line}"
    let d := ("Zhebang." ++ decl).toName
    let p := ("Zhebang." ++ proof).toName
    let some (.thmInfo _) := env.find? p | throwError "未找到定理 {p}"
    unless (dependencies env p).contains d do
      logError m!"{title}：{p} 没有引用 {d}"

-- 反向索引只记录项目内实际依赖的登记定义。
run_cmd do
  let env ← getEnv
  let models := (← IO.FS.readFile "theories/models.tsv").splitOn "\n"
  let proofs := (← IO.FS.readFile "theories/proofs.tsv").splitOn "\n"
  let mut output := "定理\t引用的模型\n"
  for line in proofs.drop 1 do
    if line.isEmpty then continue
    let [proof, _, _] := line.splitOn "\t" | throwError "定理格式错误"
    let refs := dependencies env ("Zhebang." ++ proof).toName
    let mut hits := #[]
    for row in models.drop 1 do
      if row.isEmpty then continue
      let [title, decl, _, _] := row.splitOn "\t" | throwError "模型格式错误"
      if refs.contains ("Zhebang." ++ decl).toName then hits := hits.push title
    output := output ++ proof ++ "\t" ++ (if hits.isEmpty then "-" else String.intercalate "|" hits.toList) ++ "\n"
  let path := "theories/dependencies.tsv"
  if (← IO.getEnv "UPDATE_DEPENDENCIES") == some "1" then
    IO.FS.writeFile path output
  else if (← IO.FS.readFile path) != output then
    throwError "请运行 UPDATE_DEPENDENCIES=1 lake env lean CheckModels.lean 刷新依赖表"
