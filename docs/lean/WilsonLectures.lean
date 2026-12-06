import Mathlib

/-!
# Lean checks for "Three Lectures in Answer to Aristotle" (E. O. Wilson likeness)
Each section checks the *shape* of one argument. None checks a fact about animals.
-/

namespace WilsonLectures

/-! ## Lecture I. Selection on one gene, written as odds -/

/-- Share of the favoured variant after one generation of selection with advantage `s`. -/
noncomputable def next (s p : ℝ) : ℝ := p * (1 + s) / (p * (1 + s) + (1 - p))

/-- Odds of the variant: favoured copies per unfavoured copy. -/
noncomputable def odds (p : ℝ) : ℝ := p / (1 - p)

theorem next_mem (s p : ℝ) (hs : 0 < 1 + s) (hp0 : 0 < p) (hp1 : p < 1) :
    0 < next s p ∧ next s p < 1 := by
  have h1 : 0 < 1 - p := by linarith
  have hden : 0 < p * (1 + s) + (1 - p) := by positivity
  unfold next
  refine ⟨by positivity, ?_⟩
  rw [div_lt_one hden]; linarith

/-- One generation multiplies the odds by exactly `1 + s`. -/
theorem odds_next (s p : ℝ) (hs : 0 < 1 + s) (hp0 : 0 < p) (hp1 : p < 1) :
    odds (next s p) = (1 + s) * odds p := by
  have h1 : (1 - p) ≠ 0 := by linarith
  have hden : p * (1 + s) + (1 - p) ≠ 0 := by
    have : 0 < p * (1 + s) + (1 - p) := by nlinarith
    exact this.ne'
  unfold odds next
  have h2 : 1 - p * (1 + s) / (p * (1 + s) + (1 - p)) = (1 - p) / (p * (1 + s) + (1 - p)) := by
    field_simp; ring
  rw [h2]; field_simp

/-- After `t` generations the odds are `(1 + s)^t` times the starting odds. -/
theorem odds_iter (s p : ℝ) (hs : 0 < 1 + s) (hp0 : 0 < p) (hp1 : p < 1) :
    ∀ t : ℕ, odds ((next s)^[t] p) = (1 + s) ^ t * odds p ∧
      0 < (next s)^[t] p ∧ (next s)^[t] p < 1 := by
  intro t
  induction t with
  | zero => simp [hp0, hp1]
  | succ n ih =>
    obtain ⟨h, h0, h1⟩ := ih
    rw [Function.iterate_succ_apply']
    obtain ⟨k0, k1⟩ := next_mem s _ hs h0 h1
    refine ⟨?_, k0, k1⟩
    rw [odds_next s _ hs h0 h1, h, pow_succ]; ring

/-- A 5% advantage for 100 generations multiplies the odds by more than 100. -/
theorem hundred_generations : (100 : ℝ) < (1 + 0.05) ^ 100 := by norm_num

/-! ## Lecture II. A character fits a tree once only if its bearers form a branch -/

inductive Taxon | human | cow | dolphin | baleen | pangolin | armadillo | anteater
  deriving DecidableEq, Repr

open Taxon

/-- The branches of the Plate II tree. -/
def clades : List (Finset Taxon) :=
  [ {dolphin, baleen}, {cow, dolphin, baleen}, {pangolin, cow, dolphin, baleen},
    {human, pangolin, cow, dolphin, baleen}, {armadillo, anteater},
    {human}, {cow}, {dolphin}, {baleen}, {pangolin}, {armadillo}, {anteater},
    {human, cow, dolphin, baleen, pangolin, armadillo, anteater} ]

def fitsOnce (c : Finset Taxon) : Bool := decide (c ∈ clades)

def brokenENAM : Finset Taxon := {baleen, pangolin, armadillo, anteater}

theorem brokenENAM_not_once : fitsOnce brokenENAM = false := by decide

theorem brokenENAM_three_losses :
    fitsOnce {baleen} = true ∧ fitsOnce {pangolin} = true ∧
      fitsOnce {armadillo, anteater} = true ∧
      brokenENAM = {baleen} ∪ {pangolin} ∪ {armadillo, anteater} := by decide

/-! ## Lecture III. Relatedness among ant sisters -/

/-- Worker-to-sister relatedness (haplodiploid) when the queen mated with `k` males. -/
noncomputable def sisterR (k : ℕ) : ℝ := 1 / 4 + 1 / (2 * k)

theorem sisterR_one : sisterR 1 = 3 / 4 := by norm_num [sisterR]

/-- With two or more fathers, sisters are no closer than a worker's own daughter (1/2). -/
theorem sisterR_le_half (k : ℕ) (hk : 2 ≤ k) : sisterR k ≤ 1 / 2 := by
  unfold sisterR
  have hk' : (2 : ℝ) ≤ k := by exact_mod_cast hk
  have hpos : (0 : ℝ) < 2 * k := by positivity
  have : 1 / (2 * (k : ℝ)) ≤ 1 / 4 := by
    rw [div_le_div_iff₀ hpos (by norm_num)]; linarith
  linarith

/-- Hamilton's rule as an inequality: helping is favoured when r * b > c. -/
def hamiltonFavours (r b c : ℝ) : Prop := r * b > c

/-- One father: raising 3 sisters (r = 3/4) beats raising 2 daughters (r = 1/2). -/
theorem one_father_example : hamiltonFavours (3/4) 3 (2 * (1/2)) := by
  unfold hamiltonFavours; norm_num

end WilsonLectures

#print axioms WilsonLectures.odds_iter
#print axioms WilsonLectures.brokenENAM_three_losses
#print axioms WilsonLectures.sisterR_le_half
#print axioms WilsonLectures.one_father_example
