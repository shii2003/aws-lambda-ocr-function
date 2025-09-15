FROM amazonlinux:2

RUN yum install -y \
    gcc gcc-c++ make \
    python3 python3-devel \
    git wget tar xz bzip2 \
    which autoconf automake libtool \
    libjpeg-devel libpng-devel libtiff-devel zlib-devel \
    pkgconfig

RUN curl -L https://github.com/DanBloomberg/leptonica/releases/download/1.82.0/leptonica-1.82.0.tar.gz -o leptonica.tar.gz && \
    tar xzf leptonica.tar.gz && cd leptonica-1.82.0 && \
    ./configure && make && make install && \
    cd .. && rm -rf leptonica-* && \
    ldconfig

# Tell system where to find Leptonica
ENV LD_LIBRARY_PATH=/usr/local/lib:$LD_LIBRARY_PATH
ENV PKG_CONFIG_PATH=/usr/local/lib/pkgconfig:$PKG_CONFIG_PATH

# Install Tesseract
RUN curl -L https://github.com/tesseract-ocr/tesseract/archive/refs/tags/5.3.0.tar.gz -o tesseract.tar.gz && \
    tar xzf tesseract.tar.gz && cd tesseract-5.3.0 && \
    ./autogen.sh && ./configure && make && make install && \
    cd .. && rm -rf tesseract-* && \
    ldconfig


RUN mkdir -p /opt/bin /opt/share/tessdata /opt/python

RUN cp /usr/local/bin/tesseract /opt/bin/tesseract && \
    curl -L https://github.com/tesseract-ocr/tessdata_best/raw/main/eng.traineddata -o /opt/share/tessdata/eng.traineddata

RUN pip3 install --upgrade pip
RUN pip3 install pillow numpy opencv-python-headless pytesseract -t /opt/python

ENV TESSDATA_PREFIX=/opt/share/tessdata
