import { createSlice } from '@reduxjs/toolkit';
const authSlice = createSlice({
  name: 'auth',
  initialState: { token: null, role: 'customer' },
  reducers: {
    setSession: (state, action) => { state.token = action.payload.token; state.role = action.payload.role; },
    logout: (state) => { state.token = null; state.role = 'customer'; }
  }
});
export const { setSession, logout } = authSlice.actions;
export default authSlice.reducer;
