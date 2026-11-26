/**
 * EduPulse AI - Global Scripts
 * Modal handling, Toast notifications, Quick Task Submission & UI Interactions
 */

// Toast Notifications System
function showToast(message, type = 'info') {
    const container = document.getElementById('toastContainer');
    if (!container) return;

    const toast = document.createElement('div');
    toast.className = `pointer-events-auto flex items-center space-x-3 px-4 py-3 rounded-2xl text-xs font-semibold shadow-2xl transition-all duration-300 transform translate-y-4 opacity-0 border ${
        type === 'success' ? 'bg-emerald-950/90 text-emerald-200 border-emerald-500/40 shadow-emerald-900/30' :
        type === 'error' ? 'bg-rose-950/90 text-rose-200 border-rose-500/40 shadow-rose-900/30' :
        'bg-indigo-950/90 text-indigo-200 border-indigo-500/40 shadow-indigo-900/30'
    }`;

    const icon = type === 'success' ? '<i class="fa-solid fa-circle-check text-emerald-400 text-sm"></i>' :
                 type === 'error' ? '<i class="fa-solid fa-triangle-exclamation text-rose-400 text-sm"></i>' :
                 '<i class="fa-solid fa-circle-info text-indigo-400 text-sm"></i>';

    toast.innerHTML = `
        ${icon}
        <span class="flex-1">${message}</span>
    `;

    container.appendChild(toast);

    // Animate In
    requestAnimationFrame(() => {
        toast.classList.remove('translate-y-4', 'opacity-0');
    });

    // Remove after 3.5s
    setTimeout(() => {
        toast.classList.add('translate-y-4', 'opacity-0');
        setTimeout(() => toast.remove(), 300);
    }, 3500);
}

// Modal open/close helpers
function openModal(modalId) {
    const modal = document.getElementById(modalId);
    if (modal) {
        modal.classList.remove('hidden');
        // Set default date if date input exists
        const dueInput = modal.querySelector('input[type="date"]');
        if (dueInput && !dueInput.value) {
            const today = new Date();
            today.setDate(today.getDate() + 2);
            dueInput.value = today.toISOString().split('T')[0];
        }
    }
}

function closeModal(modalId) {
    const modal = document.getElementById(modalId);
    if (modal) modal.classList.add('hidden');
}

function getYouTubeEmbedUrl(rawUrl) {
    try {
        const u = new URL(rawUrl);
        if (u.searchParams.has('list')) {
            return `https://www.youtube.com/embed/videoseries?list=${encodeURIComponent(u.searchParams.get('list'))}&autoplay=1`;
        }
        if (u.searchParams.has('v')) {
            return `https://www.youtube.com/embed/${encodeURIComponent(u.searchParams.get('v'))}?autoplay=1`;
        }
        if (u.hostname.includes('youtu.be')) {
            const vid = u.pathname.replace('/', '');
            return `https://www.youtube.com/embed/${encodeURIComponent(vid)}?autoplay=1`;
        }
    } catch (e) {}
    return rawUrl;
}

function openVideoPlayer(url, title = 'Course Video', channel = 'YouTube') {
    const modal = document.getElementById('videoPlayerModal');
    const iframe = document.getElementById('vpIframe');
    const titleEl = document.getElementById('vpTitle');
    const chanEl = document.getElementById('vpChannel');
    const directEl = document.getElementById('vpDirectLink');
    const searchEl = document.getElementById('vpSearchLink');
    if (!modal || !iframe) {
        window.open(url, '_blank', 'noopener,noreferrer');
        return;
    }
    titleEl.textContent = title;
    chanEl.textContent = channel;
    directEl.href = url;
    searchEl.href = `https://www.youtube.com/results?search_query=${encodeURIComponent(title + ' ' + channel)}`;
    iframe.src = getYouTubeEmbedUrl(url);
    modal.classList.remove('hidden');
}

function closeVideoPlayer() {
    const modal = document.getElementById('videoPlayerModal');
    const iframe = document.getElementById('vpIframe');
    if (iframe) iframe.src = '';
    if (modal) modal.classList.add('hidden');
}

function toggleNotifDropdown() {
    const dd = document.getElementById('notifDropdown');
    if (dd) dd.classList.toggle('hidden');
}

document.addEventListener('click', (e) => {
    const wrapper = document.getElementById('notifWrapper');
    const dd = document.getElementById('notifDropdown');
    if (wrapper && dd && !wrapper.contains(e.target)) {
        dd.classList.add('hidden');
    }
});

// Close modal when clicking outside
window.addEventListener('click', (e) => {
    ['quickTaskModal', 'addSubjectModal'].forEach(id => {
        const modal = document.getElementById(id);
        if (modal && e.target === modal) {
            closeModal(id);
        }
    });
});

// Mobile menu toggle
document.addEventListener('DOMContentLoaded', () => {
    const mobileBtn = document.getElementById('mobileMenuBtn');
    const sidebar = document.getElementById('sidebar');

    if (mobileBtn && sidebar) {
        mobileBtn.addEventListener('click', () => {
            sidebar.classList.toggle('-translate-x-full');
        });
    }

    // Quick Task Form Submit
    const quickTaskForm = document.getElementById('quickTaskForm');
    if (quickTaskForm) {
        quickTaskForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            const title = document.getElementById('quickTaskTitle').value.trim();
            const subject = document.getElementById('quickTaskSubject').value.trim() || 'General';
            const priority = document.getElementById('quickTaskPriority').value;
            const due_date = document.getElementById('quickTaskDue').value;
            const estimated_minutes = document.getElementById('quickTaskMins').value;

            if (!title) return;

            try {
                const res = await fetch('/api/tasks', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({
                        title, subject, priority, due_date, estimated_minutes
                    })
                });
                const data = await res.json();
                if (data.success) {
                    showToast('Study task added to your planner! 📝', 'success');
                    closeModal('quickTaskModal');
                    quickTaskForm.reset();
                    // Reload current page to refresh counts and list
                    setTimeout(() => window.location.reload(), 600);
                } else {
                    showToast(data.error || 'Failed to save task', 'error');
                }
            } catch (err) {
                console.error(err);
                showToast('Network error saving task', 'error');
            }
        });
    }
});
