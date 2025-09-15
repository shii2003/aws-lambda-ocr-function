
FROM public.ecr.aws/lambda/python:3.12

RUN dnf install -y \
    gcc gcc-c++ make \
    git wget tar xz bzip2 \
    which autoconf automake libtool \
    libjpeg-devel libpng-devel libtiff-devel zlib-devel \
    pkgconfig \
    glibc-devel \
    glibc-langpack-en \
    && dnf clean all && \
    rm -rf /var/cache/dnf

ENV LANG=en_US.UTF-8
ENV LD_LIBRARY_PATH=/usr/local/lib:$LD_LIBRARY_PATH
ENV PKG_CONFIG_PATH=/usr/local/lib/pkgconfig:$PKG_CONFIG_PATH

RUN curl -L https://github.com/DanBloomberg/leptonica/releases/download/1.83.1/leptonica-1.83.1.tar.gz -o leptonica.tar.gz && \
    tar xzf leptonica.tar.gz && cd leptonica-1.83.1 && \
    ./configure && make && make install && \
    cd .. && rm -rf leptonica-* && \
    /sbin/ldconfig

# Install Tesseract from source
RUN curl -L https://github.com/tesseract-ocr/tesseract/archive/refs/tags/5.3.3.tar.gz -o tesseract.tar.gz && \
    tar xzf tesseract.tar.gz && cd tesseract-5.3.3 && \
    ./autogen.sh && ./configure && make && make install && \
    cd .. && rm -rf tesseract-* && \
    /sbin/ldconfig

RUN mkdir -p /opt/bin /opt/lib /opt/share/tessdata /opt/python

RUN cp /usr/local/bin/tesseract /opt/bin/ && \
    ldd /usr/local/bin/tesseract | grep -E 'libtesseract|liblept' | awk '{print $3}' | xargs -I {} cp {} /opt/lib/

RUN curl -L https://github.com/tesseract-ocr/tessdata_best/raw/main/eng.traineddata -o /opt/share/tessdata/eng.traineddata

RUN pip3 install \
    --platform manylinux2014_x86_64 \
    --target="/opt/python" \
    --only-binary=:all: \
    pillow numpy opencv-python-headless pytesseract

CMD ["/bin/bash"]