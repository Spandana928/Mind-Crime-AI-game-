import { Routes } from '@angular/router';
import { authGuard } from './core/guards/auth.guard';

export const routes: Routes = [
  {
    path: '',
    loadComponent: () => import('./features/landing/landing.component').then((m) => m.LandingComponent),
  },
  {
    path: 'auth/login',
    loadComponent: () => import('./features/authentication/auth.component').then((m) => m.AuthComponent),
    data: { mode: 'login' },
  },
  {
    path: 'auth/register',
    loadComponent: () => import('./features/authentication/auth.component').then((m) => m.AuthComponent),
    data: { mode: 'register' },
  },
  {
    path: 'auth/forgot',
    loadComponent: () => import('./features/authentication/auth.component').then((m) => m.AuthComponent),
    data: { mode: 'forgot' },
  },
  {
    path: 'auth',
    redirectTo: 'auth/login',
    pathMatch: 'full',
  },
  {
    path: '',
    loadComponent: () => import('./layouts/app-shell.component').then((m) => m.AppShellComponent),
    children: [
      {
        path: 'dashboard',
        canActivate: [authGuard],
        loadComponent: () => import('./features/dashboard/dashboard.component').then((m) => m.DashboardComponent),
      },
      {
        path: 'cases',
        loadComponent: () => import('./features/case-selection/case-selection.component').then((m) => m.CaseSelectionComponent),
      },
      {
        path: 'briefing/:caseId',
        loadComponent: () => import('./features/case-briefing/case-briefing.component').then((m) => m.CaseBriefingComponent),
      },
      {
        path: 'leaderboard',
        loadComponent: () => import('./features/leaderboard/leaderboard.component').then((m) => m.LeaderboardComponent),
      },
      {
        path: 'achievements',
        canActivate: [authGuard],
        loadComponent: () => import('./features/achievements/achievements.component').then((m) => m.AchievementsComponent),
      },
      {
        path: 'profile',
        canActivate: [authGuard],
        loadComponent: () => import('./features/profile/profile.component').then((m) => m.ProfileComponent),
      },
      {
        path: 'settings',
        loadComponent: () => import('./features/settings/settings.component').then((m) => m.SettingsComponent),
      },
      {
        path: 'admin',
        canActivate: [authGuard],
        loadComponent: () => import('./features/admin/admin.component').then((m) => m.AdminComponent),
      },
    ],
  },
  {
    path: 'play/:sessionId',
    canActivate: [authGuard],
    loadComponent: () => import('./layouts/case-workspace.component').then((m) => m.CaseWorkspaceComponent),
    children: [
      { path: '', redirectTo: 'scene', pathMatch: 'full' },
      {
        path: 'scene',
        loadComponent: () => import('./features/crime-scene/crime-scene.component').then((m) => m.CrimeSceneComponent),
      },
      {
        path: 'interrogation',
        loadComponent: () => import('./features/interrogation/interrogation.component').then((m) => m.InterrogationComponent),
      },
      {
        path: 'evidence',
        loadComponent: () => import('./features/evidence-locker/evidence-locker.component').then((m) => m.EvidenceLockerComponent),
      },
      {
        path: 'board',
        loadComponent: () => import('./features/evidence-board/evidence-board.component').then((m) => m.EvidenceBoardComponent),
      },
      {
        path: 'timeline',
        loadComponent: () => import('./features/timeline/timeline.component').then((m) => m.TimelineComponent),
      },
      {
        path: 'notebook',
        loadComponent: () => import('./features/detective-notebook/detective-notebook.component').then((m) => m.DetectiveNotebookComponent),
      },
      {
        path: 'accuse',
        loadComponent: () => import('./features/accusation/accusation.component').then((m) => m.AccusationComponent),
      },
      {
        path: 'results',
        loadComponent: () => import('./features/results/results.component').then((m) => m.ResultsComponent),
      },
    ],
  },
  { path: '**', redirectTo: '' },
];
