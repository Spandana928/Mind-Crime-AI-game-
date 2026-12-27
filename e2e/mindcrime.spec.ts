import { test, expect } from '@playwright/test';

test.describe('MindCrime AI — End-to-End Investigation Flow', () => {
  test('completes full Midnight Mansion investigation from landing to verdict', async ({ page }) => {
    await page.goto('/');
    await expect(page.getByText('MINDCRIME')).toBeVisible();
    await expect(page.getByText('Everyone has a secret. Can you uncover the truth?')).toBeVisible();

    // Launch Guest Demo straight into The Midnight Mansion Mystery
    await page.getByRole('button', { name: /Play Demo/i }).click();
    await expect(page).toHaveURL(/\/play\/.*\/scene/);
    await expect(page.getByText('The Midnight Mansion Mystery')).toBeVisible();

    // Inspect crime scene hotspot (keyboard-accessible button)
    await page.getByRole('button', { name: /Mahogany Desk/i }).click();
    await expect(page.getByText('Unsigned Business Termination Letter')).toBeVisible();

    await page.getByRole('button', { name: /Side Door Latch/i }).click();
    await expect(page.getByText(/Bent Silver Cufflink/i)).toBeVisible();

    // Navigate to Interrogation Room
    await page.getByRole('link', { name: /Interrogate/i }).click();
    await expect(page).toHaveURL(/\/interrogation/);
    await page.getByRole('button', { name: /Michael Carter/i }).click();
    await page.getByRole('button', { name: /Where were you/i }).click();
    await expect(page.getByText(/9:30 PM/i).first()).toBeVisible();

    // Present contradicting security record
    await page.getByRole('button', { name: /East Gate Security Camera/i }).click();
    await expect(page.getByText(/Proven Contradiction Detected/i)).toBeVisible();

    // Evidence Board
    await page.getByRole('link', { name: /Board/i }).click();
    await expect(page.getByText('Interactive Evidence Board')).toBeVisible();

    // Timeline Reconstruction
    await page.getByRole('link', { name: /Timeline/i }).click();
    await page.getByPlaceholder('e.g. 10:14 PM').fill('10:14 PM');
    await page.getByPlaceholder('Describe what happened...').fill('Michael re-entered via East Gate code #02');
    await page.getByRole('button', { name: /\+ Add to Timeline/i }).click();
    await expect(page.getByText('10:14 PM')).toBeVisible();

    // Detective Notebook
    await page.getByRole('link', { name: /Notebook/i }).click();
    await page.getByRole('button', { name: /\+ New Note/i }).click();
    await page.getByRole('button', { name: /^Save$/i }).first().click();

    // Final Accusation & Verdict
    await page.getByRole('link', { name: /Accuse/i }).click();
    await page.getByRole('button', { name: /Michael Carter/i }).click();
    await page.getByPlaceholder(/Preventing termination/i).fill('Preventing termination over offshore audit embezzlement');
    await page.getByPlaceholder(/Explain how the evidence/i).fill(
      'Michael lied about leaving at 9:30 PM. East Gate security logs and the monogrammed cufflink prove he returned.'
    );
    await page.getByRole('button', { name: /Submit Final Verdict/i }).click();
    await page.getByRole('button', { name: /Confirm & Reveal Truth/i }).click();

    await expect(page).toHaveURL(/\/results/);
    await expect(page.getByText('CASE SOLVED')).toBeVisible();
    await expect(page.getByText(/40\/40/)).toBeVisible();
  });
});
