"""Dev-only: reads exact COM slots and GUIDs from the Windows SDK and writes winconst.blood."""
import subprocess, sys, os, tempfile
clang = r"C:\Program Files\LLVM\bin\clang.exe"
V = {
 "IUnknown": "QueryInterface Release",
 "IDXGIFactory1": "EnumAdapters1", "IDXGIAdapter1": "EnumOutputs", "IDXGIOutput": "GetDesc",
 "IDXGIOutput1": "DuplicateOutput",
 "IDXGIOutputDuplication": "GetDesc AcquireNextFrame ReleaseFrame", "IDXGISurface1": "GetDC ReleaseDC",
 "ID3D11Device": "CreateTexture2D", "ID3D11DeviceContext": "CopyResource Flush",
 "ID3D10Multithread": "SetMultithreadProtected",
 "ID3D11VideoDevice": "CreateVideoProcessor CreateVideoProcessorInputView CreateVideoProcessorOutputView CreateVideoProcessorEnumerator",
 "ID3D11VideoContext": "VideoProcessorBlt VideoProcessorSetOutputColorSpace VideoProcessorSetStreamColorSpace VideoProcessorSetStreamAutoProcessingMode VideoProcessorSetStreamFrameFormat",
 "IMFDXGIDeviceManager": "ResetDevice",
 "IMFAttributes": "SetUINT32 SetUINT64 SetGUID SetUnknown",
 "IMFVideoSampleAllocatorEx": "SetDirectXManager AllocateSample InitializeSampleAllocatorEx UninitializeSampleAllocator",
 "IMFSample": "SetSampleTime SetSampleDuration GetBufferByIndex AddBuffer ConvertToContiguousBuffer",
 "IMFDXGIBuffer": "GetResource GetSubresourceIndex",
 "IMFMediaBuffer": "Lock Unlock SetCurrentLength GetMaxLength",
 "IMFSinkWriter": "AddStream SetInputMediaType BeginWriting WriteSample Finalize",
 "IMFSourceReader": "SetStreamSelection SetCurrentMediaType GetCurrentMediaType SetCurrentPosition ReadSample",
 "IMFMediaType": "GetUINT64 GetUINT32",
 "IMMDeviceEnumerator": "GetDefaultAudioEndpoint", "IMMDevice": "Activate GetId",
 "IAudioClient": "Initialize GetService Start Stop",
 "IAudioCaptureClient": "GetBuffer ReleaseBuffer GetNextPacketSize",
 "IWICImagingFactory": "CreateEncoder CreateStream CreateBitmapFromMemory",
 "IWICStream": "InitializeFromFilename",
 "IWICBitmapEncoder": "Initialize CreateNewFrame Commit",
 "IWICBitmapFrameEncode": "Initialize SetSize SetPixelFormat WritePixels WriteSource Commit",
}
G = """IID_IDXGIFactory1 IID_IDXGIOutput1 IID_IDXGISurface1 IID_ID3D11Texture2D IID_ID3D10Multithread
IID_ID3D11VideoDevice IID_ID3D11VideoContext IID_IMFDXGIBuffer IID_IMFVideoSampleAllocatorEx
CLSID_MMDeviceEnumerator IID_IMMDeviceEnumerator IID_IAudioClient IID_IAudioCaptureClient
CLSID_WICImagingFactory IID_IWICImagingFactory GUID_ContainerFormatJpeg GUID_WICPixelFormat24bppBGR GUID_WICPixelFormat32bppBGR
MF_MT_MAJOR_TYPE MF_MT_SUBTYPE MF_MT_FRAME_SIZE MF_MT_FRAME_RATE MF_MT_PIXEL_ASPECT_RATIO MF_MT_INTERLACE_MODE
MF_MT_AVG_BITRATE MF_MT_MPEG2_PROFILE MF_MT_YUV_MATRIX MF_MT_VIDEO_PRIMARIES MF_MT_TRANSFER_FUNCTION MF_MT_VIDEO_NOMINAL_RANGE
MF_MT_MAX_KEYFRAME_SPACING MF_MT_ALL_SAMPLES_INDEPENDENT MF_MT_DEFAULT_STRIDE
MF_MT_AUDIO_NUM_CHANNELS MF_MT_AUDIO_SAMPLES_PER_SECOND MF_MT_AUDIO_BITS_PER_SAMPLE MF_MT_AUDIO_BLOCK_ALIGNMENT MF_MT_AUDIO_AVG_BYTES_PER_SECOND
MFMediaType_Video MFMediaType_Audio MFVideoFormat_H264 MFVideoFormat_NV12 MFVideoFormat_RGB32 MFAudioFormat_AAC MFAudioFormat_PCM
MF_READWRITE_ENABLE_HARDWARE_TRANSFORMS MF_SINK_WRITER_D3D_MANAGER MF_SINK_WRITER_DISABLE_THROTTLING MF_LOW_LATENCY
MF_SOURCE_READER_ENABLE_VIDEO_PROCESSING MF_SA_D3D11_BINDFLAGS MF_SA_D3D11_USAGE
CODECAPI_AVEncMPVGOPSize CODECAPI_AVEncCommonRateControlMode CODECAPI_AVEncCommonQuality""".split()
import glob, re, uuid
MISSING = {"CLSID_MMDeviceEnumerator":"MMDeviceEnumerator","IID_IMMDeviceEnumerator":"IMMDeviceEnumerator","IID_IAudioClient":"IAudioClient","IID_IAudioCaptureClient":"IAudioCaptureClient"}
text = "".join(open(glob.glob(r"C:\Program Files (x86)\Windows Kits\10\Include\*\um\\" + h)[0]).read() for h in ("mmdeviceapi.h", "audioclient.h"))
extra = ""
for g, name in MISSING.items():
    m = re.search(r'(?:MIDL_INTERFACE|DECLSPEC_UUID)\("([0-9A-Fa-f-]{36})"\)\s+' + name + r"\b", text)
    b = uuid.UUID(m.group(1)).bytes_le
    extra += f"pub const {g.upper()}: [u64; 2] = [0x{int.from_bytes(b[:8],'little'):016x}, 0x{int.from_bytes(b[8:],'little'):016x}]\n"
    G.remove(g)
src = """#define COBJMACROS
#define INITGUID
#define _CRT_SECURE_NO_WARNINGS
#include <windows.h>
#include <stdio.h>
#include <stddef.h>
#include <d3d11.h>
#include <d3d10.h>
#include <dxgi1_2.h>
#include <mfapi.h>
#include <mfidl.h>
#include <mfreadwrite.h>
#include <mmdeviceapi.h>
#include <audioclient.h>
#include <wincodec.h>
#include <codecapi.h>
int main(void){
"""
for i, ms in V.items():
    for m in ms.split():
        src += f'printf("pub const {i.upper()}_{m.upper()}: u64 = %zu\\n", offsetof({i}Vtbl,{m})/8);\n'
for g in G:
    src += f'{{const GUID*g=&{g};unsigned long long*q=(void*)g;printf("pub const {g.upper()}: [u64; 2] = [0x%016llx, 0x%016llx]\\n",q[0],q[1]);}}\n'
for t in "D3D11_TEXTURE2D_DESC D3D11_VIDEO_PROCESSOR_CONTENT_DESC D3D11_VIDEO_PROCESSOR_STREAM D3D11_VIDEO_PROCESSOR_INPUT_VIEW_DESC D3D11_VIDEO_PROCESSOR_OUTPUT_VIEW_DESC DXGI_OUTDUPL_FRAME_INFO DXGI_OUTDUPL_DESC DXGI_OUTPUT_DESC WNDCLASSEXW MSG CURSORINFO ICONINFO MONITORINFO DEVMODEW DISPLAY_DEVICEW WAVEFORMATEX STARTUPINFOW PROPVARIANT".split():
    src += f'fprintf(stderr,"// size {t} %zu\\n", sizeof({t}));\n'
for t, f in [("D3D11_VIDEO_PROCESSOR_STREAM","pInputSurface"),("DXGI_OUTPUT_DESC","DesktopCoordinates"),("DXGI_OUTPUT_DESC","AttachedToDesktop"),("MSG","message"),("MSG","wParam"),("CURSORINFO","hCursor"),("CURSORINFO","ptScreenPos"),("DEVMODEW","dmSize"),("DEVMODEW","dmPosition"),("DEVMODEW","dmPelsWidth"),("DISPLAY_DEVICEW","StateFlags"),("DISPLAY_DEVICEW","DeviceName"),("WNDCLASSEXW","lpfnWndProc"),("WNDCLASSEXW","hInstance"),("WNDCLASSEXW","lpszClassName"),("PROPVARIANT","hVal"),("MONITORINFO","rcWork"),("DXGI_OUTDUPL_DESC","ModeDesc"),("ICONINFO","hbmMask")]:
    src += f'fprintf(stderr,"// off {t}.{f} %zu\\n", offsetof({t},{f}));\n'
src += "return 0;}\n"
d = tempfile.mkdtemp(); c = os.path.join(d, "g.c"); e = os.path.join(d, "g.exe")
open(c, "w").write(src)
subprocess.run([clang, c, "-w", "-o", e, "-lmfuuid", "-ldxguid", "-lole32", "-luuid", "-lstrmiids", "-lwindowscodecs"], check=True)
r = subprocess.run([e], capture_output=True, text=True, check=True)
open(sys.argv[1], "w", newline="\n").write("/// Generated by tools/gen.py from the Windows SDK. Do not edit.\nnamespace recorder\n\n" + r.stdout + extra)
print(r.stderr)
