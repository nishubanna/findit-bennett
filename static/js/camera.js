/**
 * Camera & Gallery Image Uploader Module
 * Provides seamless webcam/mobile camera capture and file gallery selection.
 */

document.addEventListener('DOMContentLoaded', () => {
  const btnTakePhoto = document.getElementById('btnTakePhoto');
  const btnChooseGallery = document.getElementById('btnChooseGallery');
  const fileInput = document.getElementById('photoFileInput');
  const base64Input = document.getElementById('photo_base64');
  const previewBox = document.getElementById('imagePreviewBox');
  const previewImg = document.getElementById('imagePreviewImg');
  const btnRemovePreview = document.getElementById('btnRemovePreview');
  const uploaderBox = document.getElementById('photoUploaderBox');

  // Camera Modal Elements
  const cameraModal = document.getElementById('cameraModal');
  const cameraVideo = document.getElementById('cameraVideo');
  const cameraCanvas = document.getElementById('cameraCanvas');
  const btnCaptureSnapshot = document.getElementById('btnCaptureSnapshot');
  const btnCloseCamera = document.getElementById('btnCloseCamera');
  const cameraErrorMsg = document.getElementById('cameraErrorMsg');

  let mediaStream = null;

  // 1. CHOOSE FROM GALLERY HANDLER
  if (btnChooseGallery && fileInput) {
    btnChooseGallery.addEventListener('click', () => {
      fileInput.click();
    });

    fileInput.addEventListener('change', (e) => {
      const file = e.target.files[0];
      if (file) {
        // Clear camera base64 if gallery file is selected
        if (base64Input) base64Input.value = '';
        
        const reader = new FileReader();
        reader.onload = (event) => {
          showPreview(event.target.result);
        };
        reader.readAsDataURL(file);
      }
    });
  }

  // 2. DRAG AND DROP HANDLER
  if (uploaderBox && fileInput) {
    ['dragenter', 'dragover'].forEach(eventName => {
      uploaderBox.addEventListener(eventName, (e) => {
        e.preventDefault();
        e.stopPropagation();
        uploaderBox.style.borderColor = '#0284c7';
        uploaderBox.style.backgroundColor = '#f0f9ff';
      });
    });

    ['dragleave', 'drop'].forEach(eventName => {
      uploaderBox.addEventListener(eventName, (e) => {
        e.preventDefault();
        e.stopPropagation();
        uploaderBox.style.borderColor = '#cbd5e1';
        uploaderBox.style.backgroundColor = '#f8fafc';
      });
    });

    uploaderBox.addEventListener('drop', (e) => {
      const dt = e.dataTransfer;
      const files = dt.files;
      if (files.length > 0) {
        fileInput.files = files;
        const reader = new FileReader();
        reader.onload = (event) => {
          if (base64Input) base64Input.value = '';
          showPreview(event.target.result);
        };
        reader.readAsDataURL(files[0]);
      }
    });
  }

  // 3. TAKE PHOTO (WEBCAM / MOBILE CAMERA) HANDLER
  if (btnTakePhoto && cameraModal) {
    btnTakePhoto.addEventListener('click', async () => {
      cameraModal.style.display = 'flex';
      cameraErrorMsg.style.display = 'none';
      await startCamera();
    });

    if (btnCloseCamera) {
      btnCloseCamera.addEventListener('click', stopCamera);
    }

    if (btnCaptureSnapshot) {
      btnCaptureSnapshot.addEventListener('click', () => {
        if (!mediaStream) return;

        const width = cameraVideo.videoWidth || 640;
        const height = cameraVideo.videoHeight || 480;

        cameraCanvas.width = width;
        cameraCanvas.height = height;
        const context = cameraCanvas.getContext('2d');
        context.drawImage(cameraVideo, 0, 0, width, height);

        // Convert canvas image to JPEG base64 Data URL
        const dataUrl = cameraCanvas.toDataURL('image/jpeg', 0.85);

        if (base64Input) {
          base64Input.value = dataUrl;
        }
        // Clear file input if camera snapshot was taken
        if (fileInput) {
          fileInput.value = '';
        }

        showPreview(dataUrl);
        stopCamera();
      });
    }
  }

  // Camera Helper Functions
  async function startCamera() {
    try {
      // First try rear camera for mobile phones, fallback to default user camera
      const constraints = {
        video: {
          facingMode: { ideal: 'environment' },
          width: { ideal: 1280 },
          height: { ideal: 720 }
        },
        audio: false
      };

      mediaStream = await navigator.mediaDevices.getUserMedia(constraints);
      cameraVideo.srcObject = mediaStream;
      await cameraVideo.play();
    } catch (err) {
      console.warn('Primary camera access failed, trying default camera:', err);
      try {
        mediaStream = await navigator.mediaDevices.getUserMedia({ video: true, audio: false });
        cameraVideo.srcObject = mediaStream;
        await cameraVideo.play();
      } catch (fallbackErr) {
        console.error('Camera access completely blocked:', fallbackErr);
        cameraErrorMsg.textContent = 'Camera permission was denied or device has no accessible camera. Please select "Choose from Gallery" or upload a saved photo.';
        cameraErrorMsg.style.display = 'block';
      }
    }
  }

  function stopCamera() {
    if (mediaStream) {
      mediaStream.getTracks().forEach(track => track.stop());
      mediaStream = null;
    }
    if (cameraVideo) {
      cameraVideo.srcObject = null;
    }
    if (cameraModal) {
      cameraModal.style.display = 'none';
    }
  }

  // 4. PREVIEW MANAGEMENT
  function showPreview(src) {
    if (previewImg && previewBox) {
      previewImg.src = src;
      previewBox.style.display = 'block';
    }
  }

  if (btnRemovePreview) {
    btnRemovePreview.addEventListener('click', () => {
      if (previewBox) previewBox.style.display = 'none';
      if (previewImg) previewImg.src = '';
      if (fileInput) fileInput.value = '';
      if (base64Input) base64Input.value = '';
    });
  }
});
