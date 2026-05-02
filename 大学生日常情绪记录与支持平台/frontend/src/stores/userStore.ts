import { create } from 'zustand'

interface UserState {
  userId: number | null
  username: string | null
  settings: {
    reminderEnabled: boolean
    reminderTime: string
    privacyMode: boolean
  }
  setUser: (userId: number, username: string) => void
  updateSettings: (settings: Partial<UserState['settings']>) => void
  logout: () => void
}

export const useUserStore = create<UserState>((set) => ({
  userId: null,
  username: null,
  settings: {
    reminderEnabled: true,
    reminderTime: '21:00',
    privacyMode: false,
  },
  setUser: (userId, username) => set({ userId, username }),
  updateSettings: (newSettings) =>
    set((state) => ({
      settings: { ...state.settings, ...newSettings },
    })),
  logout: () =>
    set({
      userId: null,
      username: null,
      settings: {
        reminderEnabled: true,
        reminderTime: '21:00',
        privacyMode: false,
      },
    }),
}))
