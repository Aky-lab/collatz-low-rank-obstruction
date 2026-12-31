-- Low-bit restrictions at an arbitrary marked position.
theorem lowBits (n k X U x y W : Nat) (lo : X ≤ y) (hi : x ≤ U)
    (wave : 2^n*y=3^k*x+W) (small : W ≤ 3^k*(2^n-1)) :
    2^n*X ≤ 3^k*(U+2^n-1) := by
  apply Nat.le_trans (Nat.mul_le_mul_left (2^n) lo)
  rw [wave,show U+2^n-1=U+(2^n-1) by have := Nat.two_pow_pos n; omega,Nat.mul_add]
  exact Nat.add_le_add (Nat.mul_le_mul_left _ hi) small

theorem entropy (t : Nat) : (8^8)^ (25*t) ≤ (3^3*5^5)^(25*t)*2^(192*t) := by
  rw [Nat.pow_mul,Nat.pow_mul,Nat.pow_mul,←Nat.mul_pow]
  exact Nat.pow_le_pow_left (by decide) _
#print axioms lowBits
#print axioms entropy

-- An actual shortcut orbit, including the affine remainder bound.
def shortcut (x : Nat) := if x % 2 = 0 then x / 2 else (3*x+1)/2

def iter (x : Nat) : Nat → Nat
 | 0 => x
 | n+1 => shortcut (iter x n)

def weight (x : Nat) : Nat → Nat
 | 0 => 1
 | n+1 => if iter x n % 2 = 0 then weight x n else 3*weight x n

theorem affineWave (x n : Nat) :
    ∃ W, 2^n * iter x n = weight x n * x + W ∧
      W + weight x n ≤ weight x n * 2^n ∧ 1 ≤ weight x n := by
  induction n with
  | zero => exact ⟨0, by simp [iter, weight]⟩
  | succ n ih =>
    obtain ⟨W, eq, bd, pos⟩ := ih
    rw [iter,weight,Nat.pow_succ]
    by_cases h : iter x n % 2 = 0
    · rw [ite_eq_left h, Nat.mul_assoc (2^n), show 2*shortcut (iter x n)=iter x n by
        unfold shortcut; rw [ite_eq_left h]; omega]
      exact ⟨W,eq,by rw [←Nat.mul_assoc]; omega,pos⟩
    · rw [ite_eq_right h,Nat.mul_assoc (2^n),show 2*shortcut (iter x n)=3*iter x n+1 by
        unfold shortcut; rw [ite_eq_right h]; omega]
      refine ⟨3*W+2^n, ?_, ?_, by omega⟩
      · rw [Nat.mul_add, Nat.mul_one, Nat.mul_left_comm (2^n) 3, eq, Nat.mul_add,
            Nat.mul_assoc 3 (weight x n)]
        omega
      · have ge := Nat.mul_le_mul_right (2^n) pos
        rw [Nat.one_mul] at ge
        rw [Nat.mul_assoc 3, ←Nat.mul_assoc (weight x n)]
        omega
#print axioms affineWave
