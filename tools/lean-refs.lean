/-
Print, for every declaration of the given modules that is under one of the given roots, the declarations its type
and its value refer to, one JSON object a line. Run by tools/lean-refs.py inside a build of the proof:

    lake env lean --run <this file> <roots, comma-separated> <names, comma-separated> <module> ...

It imports the compiled modules and reads the environment; nothing is elaborated. A line is

    {"n": name, "k": kind, "m": module, "t": [names its type refers to], "v": [names its value refers to],
     "lib": how many declarations outside the roots the two refer to}

where `t` and `v` hold only declarations under the roots, sorted, and `v` leaves out what `t` has. A name is
printed as Lean prints it, so a private name keeps its `_private.<module>.0.` prefix. The kind is the constructor
of Lean's ConstantInfo: axiom, def, theorem, opaque, quot, inductive, ctor, recursor.

After those lines comes one line for each of the given names, in the order given:

    {"of": name, "axioms": [every axiom its type and value reach], "reached": how many declarations they reach}

where reaching follows the references of types and values through every declaration, the library's included, and
from an inductive type to its constructors, from a constructor or a recursor to its type. It is this file's own
walk, not Lean's `#print axioms`.
-/
import Lean
open Lean

def kindOf : ConstantInfo → String
  | .axiomInfo _ => "axiom"
  | .defnInfo _ => "def"
  | .thmInfo _ => "theorem"
  | .opaqueInfo _ => "opaque"
  | .quotInfo _ => "quot"
  | .inductInfo _ => "inductive"
  | .ctorInfo _ => "ctor"
  | .recInfo _ => "recursor"

/-- The declarations a declaration refers to: those of its type and value, and the others of its inductive block. -/
def refsOf (ci : ConstantInfo) : Array Name :=
  let base := ci.type.getUsedConstants ++ (match ci.value? (allowOpaque := true) with
    | some v => v.getUsedConstants
    | none => #[])
  match ci with
  | .inductInfo v => base ++ v.ctors.toArray ++ v.all.toArray
  | .ctorInfo v => base.push v.induct
  | .recInfo v => base ++ v.all.toArray
  | _ => base

def sortedNames (xs : Array Name) : Array String :=
  (xs.map (·.toString)).qsort (· < ·)

unsafe def main (args : List String) : IO Unit := do
  match args with
  | [] | [_] => throw <| IO.userError "usage: lean-refs.lean <roots> <names> <module> ..."
  | rootsArg :: namesArg :: modArgs =>
    let roots := (rootsArg.splitOn ",").map String.toName
    let inRoots (m : Name) : Bool := roots.any (fun r => r.isPrefixOf m)
    initSearchPath (← findSysroot)
    let imports := modArgs.toArray.map (fun s => ({ module := s.toName } : Import))
    let env ← importModules imports {} (trustLevel := 1024) (loadExts := false)
    let modNames := env.header.moduleNames
    let moduleOf (n : Name) : Option Name := (env.getModuleIdxFor? n).map (fun i => modNames[i.toNat]!)
    let out ← IO.getStdout
    let mut count := 0
    for (n, ci) in env.constants.map₁.toList do
      match moduleOf n with
      | none => pure ()
      | some m =>
        if inRoots m then
          let tUsed := ci.type.getUsedConstants
          let vUsed := match ci.value? (allowOpaque := true) with
            | some v => v.getUsedConstants
            | none => #[]
          let ours (x : Name) : Bool := match moduleOf x with
            | some mx => inRoots mx
            | none => false
          let tSet : NameSet := tUsed.foldl (fun s x => s.insert x) {}
          let vSet : NameSet := vUsed.foldl (fun s x => if tSet.contains x then s else s.insert x) {}
          let tOurs := tSet.toArray.filter ours
          let vOurs := vSet.toArray.filter ours
          let lib := (tSet.toArray.filter (fun x => !ours x)).size + (vSet.toArray.filter (fun x => !ours x)).size
          let j := Json.mkObj [
            ("n", toJson n.toString), ("k", toJson (kindOf ci)), ("m", toJson m.toString),
            ("t", toJson (sortedNames tOurs)), ("v", toJson (sortedNames vOurs)), ("lib", toJson lib)]
          out.putStrLn j.compress
          count := count + 1
    for nm in (namesArg.splitOn ",").map String.toName do
      match env.find? nm with
      | none => throw <| IO.userError s!"lean-refs: no declaration {nm}"
      | some _ =>
        let mut seen : NameSet := ({} : NameSet).insert nm
        let mut todo : Array Name := #[nm]
        let mut axioms : Array Name := #[]
        while !todo.isEmpty do
          let x := todo.back!
          todo := todo.pop
          match env.find? x with
          | none => throw <| IO.userError s!"lean-refs: {nm} reaches {x}, which is no declaration"
          | some ci =>
            if let .axiomInfo _ := ci then axioms := axioms.push x
            for y in refsOf ci do
              if !seen.contains y then
                seen := seen.insert y
                todo := todo.push y
        out.putStrLn (Json.mkObj [("of", toJson nm.toString), ("axioms", toJson (sortedNames axioms)),
          ("reached", toJson seen.size)]).compress
    IO.eprintln s!"lean-refs: {count} declarations under {rootsArg} in {modArgs.length} modules"
