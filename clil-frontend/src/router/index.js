import { createRouter, createWebHistory } from 'vue-router'

// Lazy-loaded Komponenten für bessere Performance
const ConversationHistoryView = () => import('@/views/ConversationHistoryView.vue')
const Dashboard = () => import('@/views/Dashboard.vue')
const CreateMaterial = () => import('@/views/CreateMaterial.vue')
const EditMaterial = () => import('@/views/EditMaterial.vue')
const MaterialsList = () => import('@/views/MaterialsList.vue')
const MaterialDetails = () => import('@/views/MaterialDetails.vue')
const TemplateLibrary = () => import('@/views/TemplateLibrary.vue')
const Settings = () => import('@/views/Settings.vue')
const NotFound = () => import('@/views/NotFound.vue')
const MaterialsGrid = () => import('@/views/MaterialsGrid.vue') // Import hinzugefügt
const LoginView = () => import('@/views/LoginView.vue')
const RegisterView = () => import('@/views/RegisterView.vue')
const DocumentsView = () => import('@/views/DocumentsView.vue')
const QueryView = () => import('@/views/QueryView.vue')
const AdminView = () => import('@/views/AdminView.vue')

const routes = [
  {
    path: '/login',
    name: 'login',
    component: LoginView,
    meta: { titleKey: 'views.login.signIn', noLayout: true }
  },
  {
    path: '/register',
    name: 'register',
    component: RegisterView,
    meta: { titleKey: 'views.register.title', noLayout: true }
  },
  {
    path: '/',
    name: 'dashboard',
    component: Dashboard,
    meta: { titleKey: 'common.navigation.dashboard', requiresAuth: true }
  },
  {
    path: '/create',
    name: 'create',
    component: CreateMaterial,
    props: route => ({ templateId: route.query.template, type: route.query.type }),
    meta: { titleKey: 'views.create.title', requiresAuth: true }
  },
  {
    path: '/edit/:id',
    name: 'edit',
    component: EditMaterial,
    props: route => ({ id: route.params.id }),
    meta: { titleKey: 'views.edit.title', requiresAuth: true }
  },
  {
    path: '/materials',
    component: MaterialsList,
    meta: { titleKey: 'views.materials.title', requiresAuth: true },
    children: [
      {
        path: '',
        name: 'materials',
        component: MaterialsGrid // Korrigierter Komponentenname
      },
      {
        path: ':id',
        name: 'material-details',
        component: MaterialDetails,
        props: true
      }
    ]
  },
  {
    path: '/documents',
    name: 'documents',
    component: DocumentsView,
    meta: { titleKey: 'views.documents.title', requiresAuth: true }
  },
  {
    path: '/query',
    name: 'query',
    component: QueryView,
    meta: { titleKey: 'views.query.title', requiresAuth: true }
  },
  {
    path: '/templates',
    name: 'templates',
    component: TemplateLibrary,
    meta: { titleKey: 'views.templates.title', requiresAuth: true }
  },
  {
    path: '/settings',
    name: 'settings',
    component: Settings,
    meta: { titleKey: 'common.labels.settings', requiresAuth: true }
  },
  {
    path: '/admin',
    name: 'admin',
    component: AdminView,
    meta: { titleKey: 'common.navigation.admin', requiresAuth: true, requiresAdmin: true }
  },
  {
    path: '/materials/:id/history',
    name: 'conversation-history',
    component: ConversationHistoryView,
    props: true,
    meta: { titleKey: 'views.history.title', requiresAuth: true }
  },
  {
    path: '/:pathMatch(.*)*',
    name: 'not-found',
    component: NotFound,
    meta: { titleKey: 'views.notFound.title' }
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes,
  scrollBehavior(to, from, savedPosition) {
    if (savedPosition) {
      return savedPosition
    } else {
      return { top: 0 }
    }
  }
})

// Global error handler für Router
router.onError((error) => {
  console.error('Router error:', error)
  // Fallback to home if component loading fails
  if (error.message.includes('Failed to fetch dynamically imported module')) {
    window.location.href = '/'
  }
})

// Navigation Guards mit Auth-Prüfung
router.beforeEach(async (to, from, next) => {
  try {
    // Überprüfe ob die Route existiert
    if (!to.matched.length) {
      console.warn('No matching route found for:', to.path)
      next({ name: 'not-found' })
      return
    }

    const isAuthenticated = !!localStorage.getItem('accessToken')

    // Geschützte Route ohne Token → Login
    if (to.meta.requiresAuth && !isAuthenticated) {
      next({ name: 'login', query: { redirect: to.fullPath } })
      return
    }

    // Admin-Route ohne Admin-Rolle → Dashboard
    if (to.meta.requiresAdmin && isAuthenticated) {
      try {
        const storedUser = JSON.parse(localStorage.getItem('user') || '{}')
        if (!storedUser.roles || !storedUser.roles.includes('ADMIN')) {
          next({ name: 'dashboard' })
          return
        }
      } catch {
        next({ name: 'dashboard' })
        return
      }
    }

    // Bereits eingeloggt → nicht nochmal Login/Register zeigen
    if ((to.name === 'login' || to.name === 'register') && isAuthenticated) {
      next({ name: 'dashboard' })
      return
    }

    next()
  } catch (error) {
    console.error('Navigation guard error:', error)
    next(false)
  }
})

export default router
