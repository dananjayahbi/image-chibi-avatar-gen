
import React, { useState, useRef, useCallback } from 'react';
import { AppState } from './types';
import { generateChibiPixelArt } from './services/geminiService';

const App: React.FC = () => {
  const [status, setStatus] = useState<AppState>(AppState.IDLE);
  const [sourceImage, setSourceImage] = useState<string | null>(null);
  const [sourceMimeType, setSourceMimeType] = useState<string>('image/png');
  const [resultImage, setResultImage] = useState<string | null>(null);
  const [errorMessage, setErrorMessage] = useState<string | null>(null);
  
  const fileInputRef = useRef<HTMLInputElement>(null);

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;

    const reader = new FileReader();
    reader.onload = (event) => {
      const result = event.target?.result as string;
      setSourceImage(result);
      setSourceMimeType(file.type);
      setResultImage(null);
      setErrorMessage(null);
      setStatus(AppState.IDLE);
    };
    reader.readAsDataURL(file);
  };

  const handleGenerate = async () => {
    if (!sourceImage) return;

    setStatus(AppState.LOADING);
    setErrorMessage(null);

    try {
      const pixelArt = await generateChibiPixelArt(sourceImage, sourceMimeType);
      setResultImage(pixelArt);
      setStatus(AppState.SUCCESS);
    } catch (err: any) {
      setErrorMessage(err.message || "Something went wrong while generating.");
      setStatus(AppState.ERROR);
    }
  };

  const reset = () => {
    setSourceImage(null);
    setResultImage(null);
    setStatus(AppState.IDLE);
    setErrorMessage(null);
    if (fileInputRef.current) fileInputRef.current.value = '';
  };

  return (
    <div className="min-h-screen flex flex-col items-center py-12 px-4 sm:px-6 lg:px-8">
      {/* Header */}
      <div className="text-center mb-12">
        <h1 className="text-4xl font-bold text-indigo-600 mb-2 tracking-tight">
          Chibi <span className="text-pink-500">Pixelize</span>
        </h1>
        <p className="text-slate-600 max-w-md mx-auto">
          Turn your everyday photos into stunning 16-bit chibi masterpieces with the power of AI.
        </p>
      </div>

      <main className="w-full max-w-4xl bg-white rounded-3xl shadow-xl overflow-hidden border border-slate-100">
        <div className="grid grid-cols-1 md:grid-cols-2 gap-8 p-8">
          
          {/* Left Side: Upload / Source */}
          <div className="flex flex-col space-y-4">
            <h2 className="text-lg font-semibold flex items-center gap-2 text-slate-800">
              <i className="fas fa-image text-indigo-500"></i> Source Photo
            </h2>
            
            <div 
              className={`relative border-2 border-dashed rounded-2xl aspect-square flex flex-center items-center justify-center transition-all ${
                sourceImage ? 'border-indigo-200' : 'border-slate-300 hover:border-indigo-400 bg-slate-50'
              }`}
            >
              {sourceImage ? (
                <div className="relative w-full h-full group">
                  <img 
                    src={sourceImage} 
                    alt="Source" 
                    className="w-full h-full object-cover rounded-2xl" 
                  />
                  <button 
                    onClick={reset}
                    className="absolute top-2 right-2 bg-white/90 p-2 rounded-full shadow hover:bg-red-50 hover:text-red-500 transition-colors"
                  >
                    <i className="fas fa-trash-alt"></i>
                  </button>
                </div>
              ) : (
                <button 
                  onClick={() => fileInputRef.current?.click()}
                  className="flex flex-col items-center gap-3 text-slate-400 hover:text-indigo-500 transition-colors"
                >
                  <div className="w-16 h-16 rounded-full bg-white shadow-sm flex items-center justify-center text-2xl">
                    <i className="fas fa-cloud-upload-alt"></i>
                  </div>
                  <span className="text-sm font-medium">Click to upload photo</span>
                </button>
              )}
              <input 
                type="file" 
                ref={fileInputRef}
                onChange={handleFileChange}
                accept="image/*"
                className="hidden"
              />
            </div>
          </div>

          {/* Right Side: Result */}
          <div className="flex flex-col space-y-4">
            <h2 className="text-lg font-semibold flex items-center gap-2 text-slate-800">
              <i className="fas fa-magic text-pink-500"></i> Pixel Result
            </h2>
            
            <div className={`relative border-2 rounded-2xl aspect-square flex flex-center items-center justify-center bg-slate-100 overflow-hidden ${
              status === AppState.LOADING ? 'animate-pulse' : ''
            }`}>
              {status === AppState.IDLE && !resultImage && (
                <div className="text-center px-6">
                  <i className="fas fa-wand-sparkles text-slate-300 text-5xl mb-3"></i>
                  <p className="text-sm text-slate-400">Ready to transform your photo</p>
                </div>
              )}

              {status === AppState.LOADING && (
                <div className="flex flex-col items-center gap-4">
                  <div className="w-12 h-12 border-4 border-indigo-500 border-t-transparent rounded-full animate-spin"></div>
                  <p className="text-sm font-medium text-indigo-600 animate-pulse">Pixelating your soul...</p>
                </div>
              )}

              {status === AppState.ERROR && (
                <div className="text-center px-6 text-red-500">
                  <i className="fas fa-exclamation-circle text-3xl mb-2"></i>
                  <p className="text-sm font-medium">{errorMessage}</p>
                </div>
              )}

              {(status === AppState.SUCCESS || resultImage) && (
                <div className="w-full h-full bg-white">
                  <img 
                    src={resultImage!} 
                    alt="Generated Pixel Art" 
                    className="w-full h-full object-contain" 
                  />
                  <a 
                    href={resultImage!} 
                    download="pixel-chibi.png"
                    className="absolute bottom-4 right-4 bg-indigo-600 text-white px-4 py-2 rounded-full shadow-lg hover:bg-indigo-700 transition-all flex items-center gap-2 text-sm"
                  >
                    <i className="fas fa-download"></i> Save
                  </a>
                </div>
              )}
            </div>
          </div>
        </div>

        {/* Action Bar */}
        <div className="bg-slate-50 border-t border-slate-100 p-6 flex justify-center">
          <button
            onClick={handleGenerate}
            disabled={!sourceImage || status === AppState.LOADING}
            className={`px-10 py-4 rounded-full font-bold text-lg shadow-lg transition-all flex items-center gap-3 ${
              !sourceImage || status === AppState.LOADING 
                ? 'bg-slate-300 cursor-not-allowed text-slate-500' 
                : 'bg-indigo-600 hover:bg-indigo-700 text-white hover:scale-105 active:scale-95'
            }`}
          >
            {status === AppState.LOADING ? (
              <>
                <i className="fas fa-circle-notch animate-spin"></i>
                Processing...
              </>
            ) : (
              <>
                <i className="fas fa-bolt text-yellow-300"></i>
                Generate Pixel Art
              </>
            )}
          </button>
        </div>
      </main>

      <footer className="mt-12 text-center text-slate-400 text-sm">
        <p>&copy; {new Date().getFullYear()} Chibi Pixelize • Powered by Gemini 2.5</p>
        <p className="mt-2 text-xs italic">"16-bit pixel art, chibi character, cute, simplified..."</p>
      </footer>
    </div>
  );
};

export default App;
