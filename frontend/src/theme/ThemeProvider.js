import React, { createContext, useContext, useMemo, useState } from 'react';
import { palette } from './palette';
const ThemeContext = createContext(null);
export const ThemeProvider = ({ children }) => {
  const [mode, setMode] = useState('light');
  const value = useMemo(() => ({ mode, colors: palette[mode], toggle: () => setMode(mode === 'light' ? 'dark' : 'light') }), [mode]);
  return <ThemeContext.Provider value={value}>{children}</ThemeContext.Provider>;
};
export const useTheme = () => useContext(ThemeContext);
