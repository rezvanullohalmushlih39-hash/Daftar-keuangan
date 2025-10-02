document.addEventListener('DOMContentLoaded', () => {
    // --- Elemen DOM ---
    const form = document.getElementById('transactionForm');
    const descriptionInput = document.getElementById('description');
    const amountInput = document.getElementById('amount');
    const typeInput = document.getElementById('type');
    const transactionList = document.getElementById('transactionList');
    const totalIncomeEl = document.getElementById('totalIncome');
    const totalExpenseEl = document.getElementById('totalExpense');
    const finalBalanceEl = document.getElementById('finalBalance');

    // --- Variabel Data (Ambil dari Local Storage atau array kosong) ---
    let transactions = JSON.parse(localStorage.getItem('monthlyFinance')) || [];

    // --- Format Mata Uang ---
    const formatRupiah = (number) => {
        return new Intl.NumberFormat('id-ID', {
            style: 'currency',
            currency: 'IDR',
            minimumFractionDigits: 0
        }).format(number);
    };

    // --- FUNGSI UTAMA ---

    function updateSummary() {
        const income = transactions
            .filter(t => t.type === 'income')
            .reduce((sum, t) => sum + t.amount, 0);

        const expense = transactions
            .filter(t => t.type === 'expense')
            .reduce((sum, t) => sum + t.amount, 0);
        
        const balance = income - expense;

        // Tampilkan di UI
        totalIncomeEl.textContent = `+ ${formatRupiah(income)}`;
        totalExpenseEl.textContent = `- ${formatRupiah(expense)}`;
        finalBalanceEl.textContent = formatRupiah(balance);

        // Ubah warna saldo akhir (opsional)
        finalBalanceEl.style.color = balance >= 0 ? '#2196F3' : '#F44336';
    }

    function renderTransactions() {
        // Kosongkan list
        transactionList.innerHTML = ''; 

        if (transactions.length === 0) {
            transactionList.innerHTML = '<li class="empty-state">Belum ada transaksi tercatat.</li>';
            return;
        }

        transactions.forEach(t => {
            const listItem = document.createElement('li');
            listItem.classList.add(t.type);
            
            const sign = t.type === 'income' ? '+' : '-';
            const formattedAmount = `${sign} ${formatRupiah(t.amount)}`;

            listItem.innerHTML = `
                <span class="transaction-desc">${t.description}</span>
                <span class="transaction-amount">${formattedAmount}</span>
                <button class="delete-btn" data-id="${t.id}" title="Hapus transaksi"><i class="fas fa-trash"></i></button>
            `;
            
            transactionList.appendChild(listItem);
        });

        updateSummary();
    }
    
    // --- PENANGANAN EVENT ---

    // 1. Tambah Transaksi
    form.addEventListener('submit', (e) => {
        e.preventDefault();

        const newTransaction = {
            id: Date.now(), // ID unik sederhana
            description: descriptionInput.value,
            amount: parseFloat(amountInput.value),
            type: typeInput.value
        };

        transactions.unshift(newTransaction); // Tambahkan di awal array
        
        // Simpan dan Render
        saveAndRender();

        // Reset Formulir
        form.reset();
        descriptionInput.focus();
    });

    // 2. Hapus Transaksi
    transactionList.addEventListener('click', (e) => {
        if (e.target.closest('.delete-btn')) {
            const idToDelete = parseInt(e.target.closest('.delete-btn').dataset.id);
            
            transactions = transactions.filter(t => t.id !== idToDelete);
            
            saveAndRender();
        }
    });

    // 3. Simpan ke Local Storage dan Render
    function saveAndRender() {
        localStorage.setItem('monthlyFinance', JSON.stringify(transactions));
        renderTransactions();
    }

    // --- INISIALISASI ---
    renderTransactions();
});