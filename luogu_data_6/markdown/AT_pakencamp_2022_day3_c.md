# AT_pakencamp_2022_day3_c Permutation of Length 26

- 难度：省选/NOI−（difficulty=6）
- 标签：二分, 哈希 hashing
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_pakencamp_2022_day3_c

## 题目描述

在本题中，将“第 $1$ 个字母”指代为字母 `a`，“第 $2$ 个字母”指代为字母 `b`，依此类推，“第 $26$ 个字母”指代为字母 `z`。

给定一个由小写英文字母组成的字符串 $S$。

你可以选择满足 $1\leq L\leq R\leq |S|$ 的整数 $L, R$，以及 $1$ 到 $26$ 的一个排列 $(p_1, p_2, \ldots, p_{26})$。随后，按照以下步骤构造新字符串 $T$：

1. 令 $S'$ 为 $S$ 的第 $L$ 个到第 $R$ 个字母组成的子串。
2. 对于所有 $1$ 到 $26$ 的整数 $i$，将 $S'$ 中的“第 $i$ 个字母”全部替换为“第 $p_i$ 个字母”。这一操作对所有 $i$ 同时进行。最终得到的字符串称为 $T$。

请你在所有可能作为 $T$ 的字符串中，找出字典序**最大的**一个。

## 输入格式

输入通过标准输入给出。

> $S$

## 输出格式

请输出答案。

## 样例

### 样例输入 #1

```text
abcba
```

### 样例输出 #1

```text
zyzx
```

### 样例输入 #2

```text
nolemonnomelon
```

### 样例输出 #2

```text
zzyxwvyz
```

### 样例输入 #3

```text
hhhhhqqqhhhhhjjhhhhhpppp
```

### 样例输出 #3

```text
zzzzzyyzzzzzxxxx
```

## 提示

### 样例解释 1

当 $L=2, R=5, (p_1, p_2, \ldots, p_{26}) = (24, 26, 25, 1, 2, 3, \ldots, 23)$ 时，$T$ 为 `zyzx`。这是所有可能的 $T$ 中，字典序最大的。

### 数据范围

- $1\leq |S|\leq 10^5$
- $S$ 仅由小写英文字母组成。

由 ChatGPT 5 翻译

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：题解：AT_pakencamp_2022_day3_c Permutation of Length 26

- 作者：ssy666666（UID 1305759）
- 发布时间：2026-07-30 17:01
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/hndnigws

## 前置知识

- 字符串哈希
- 二分

## 一些定义

这个排列有点丑，本文中将字符 $e$ 赋给 $S_i$ 表示：设 $S_i$ 是第 $u$ 个字母，$e$ 是第 $v$ 个字符，则 $p_u = v$。

定义 $S[l:r]$ 表示字符串 $S$ 中从 $l$ 到 $r$ 的字符构成的子串。

定义单个字符的大小关系为二者字典序的大小关系。特别的，我们将空字符的字典序规定为 $0$。

定义字符串 $S$ 等于字符串 $T$ 表示：$\forall i,S_i=T_i$。

定义两个字符串同构表示两个字符串对应的字典序最大的 $T$ 相等。

定义字符集的大小为 $V=26$。

## 正确解法

首先先发挥一下注意力，我们可以得到以下简单的事实：

- 我们选择的 $S$ 的子串一定是它的一个后缀。因为如果不是后缀，我们将当前子串的右端点向右移动，得到的新串的字典序肯定更大。
- 对于一个固定的串，$p$ 的确定方法大致应该是这样：我们从小到大枚举 $i \ (l \le i \le r)$，如果 $S_i$ 在 $[l,i-1]$ 没有出现过，就将其赋为当前能赋给它的最大的字母。

接着，我们考虑弱化版问题：如果整个序列只有 `a` 和 `b` 两种字母组成，答案怎么计算？

我们惊奇的发现，此时，$p$ 的取值其实只有两种（只考虑 $p_1,p_2$）：

- $p_1=26,p_2=25$
- $p_1=25,p_2=26$

并且，对于 $S[pos:n]$，我们应该把字符 `z` 赋给开头所对应的字符。因此，我们其实可以快速地得到这两个后缀对应的字典序最大的 $T$。

现在问题转化为了：我们应该如何快速地比较两个字符串的大小？

我承认你可以后缀数组，但是你发现这个方法不好拓展到更大的字符集。还有一种方法：我们知道，如果串 $P$ 大于串 $Q$，二者必然存在 $P[1:l]=Q[1:l],P_{l+1}>Q_{l+1}$。因此，只需要通过哈希加二分得到前面这一段同构的串的长度，再判断之后不相等的一个数的大小关系即可，时间复杂度 $O(n \log n)$。

好的，现在我们将这个做法拓展到字符集为 $V$ 的情况。可以发现是困难的，因为会存在 $V!$ 种不同的 $p$ 的排列方式，枚举来确定是困难的。

我们来观察一下 $S[pos,r]$ 和 $S[pos + 1,r]$ 两个字符串 $p$ 数组的关系。可以发现，设 $S_{pos}$ 是第 $r$ 个字母，设 $S[pos+1,r]$ 的 $p$ 数组为 $p^{'}$，$S[pos,r]$ 的 $p$ 数组中，$p_r=1$，对于 $p^{'}_u \le p^{'}_r$ 的 $u$，$p_u=p^{'}_u+1$，对于其他 $p^{'}_v > p^{'}_r$，$p_v=p^{'}_v$。

这样，我们可以在 $O(Vn)$ 的时间复杂度确定每个后缀的 $p$，这对于我们确定两个串的同构关系有什么帮助吗？

我们的哈希局限在对字符进行哈希来确定，其实，还有一种方法：通过对于每个 $r$，判断两个后缀中，所有第 $p_r$ 个字母出现的位置距离开头的偏移量。如果在这一段中，两个字符串所有的“偏移量”都相等，那么也是可以判断同构的。

举个例子，$S_1=\texttt{abaab}$ 中所有 `a` 出现的位置距离开头的偏移为 $\{ 0,2,3 \}$，`b` 为 $\{ 1,4 \}$，$S_2=\texttt{cdcce}$ 中 `c` 为 $\{ 0,2,3 \}$，`d` 为 $\{ 1 \}$，`e` 为 $\{ 4 \}$。我们通过顺次比较 $p_1$ 到 $p_{26}$，可以发现两串不同构。

这个同样是可以通过哈希加二分来做的。时间复杂度 $O(Vn \log n)$。

## AC Code

```cpp
#include<bits/stdc++.h>
//#define int long long
#define pii pair<int , int>
using namespace std ;
const int MAXN = 1e5 + 7 ;
char str[MAXN] ;
int num[30] ;
int now ;
int BASE1[MAXN] , BASE2[MAXN] ;

struct MyHash {
	int val ;
	int MOD ;
	
	void operator += (const int& l) {
		val += val ;
		if (val >= MOD)	val -= MOD ;
		val += l ;
		if (val >= MOD)	val -= MOD ;
		return ;
	}
};

MyHash g[26][MAXN] , h[26][MAXN] ;

pii GetVal(MyHash g[] , MyHash h[] , int l , int r) {
	int u1 = g[r].val - 1ll * g[l - 1].val * BASE1[r - l + 1] % 998244353 + 998244353 ;
	if (u1 >= 998244353)	u1 -= 998244353 ;
	
	int u2 = h[r].val - 1ll * h[l - 1].val * BASE2[r - l + 1] % 1000000007 + 1000000007 ;
	if (u2 >= 1000000007)	u2 -= 1000000007 ;
	
	return {u1 , u2} ;
}

int last[MAXN][3] ;

int mp[MAXN][26] ;
void solve() {
	cin >> (str + 1) ;
	
	int n ;
	for (n = 1 ; str[n] != 0 ; n ++) ;
	n -- ;
	
	for (int i = 0 ; i < 26 ; i ++) {
		g[i][0] = {0 , 998244353} ;
		h[i][0] = {0 , 1000000007} ;
	}
	for (int i = 0 ; i < 26 ; i ++) {
		for (int j = 1 ; j <= n ; j ++) {
			if (str[j] == 'a' + i) {
				g[i][j] = g[i][j - 1] ;
				g[i][j] += 1 ;
				h[i][j] = h[i][j - 1] ;
				h[i][j] += 1 ;
			}
			else {
				g[i][j] = g[i][j - 1] ;
				g[i][j] += 0 ;
				h[i][j] = h[i][j - 1] ;
				h[i][j] += 0 ;
			}
		}
	}
	
	for (int i = 0 ; i < 26 ; i ++) {
		mp[n + 1][i] = 25 - i ;
	}
	for (int i = n ; i >= 1 ; i --) {
		int r = str[i] - 'a' ;
		mp[i][0] = r ;
		bool flag = (mp[i + 1][0] != r) ;
		for (int j = 1 ; j < 26 ; j ++) {
			if (flag) {
				mp[i][j] = mp[i + 1][j - 1] ;
			}
			else {
				mp[i][j] = mp[i + 1][j] ;
			}
			
			if (mp[i + 1][j] == r) {
				flag = 0 ;
			}
		}
	}
	
	int pos = n ;
	for (int i = n - 1 ; i >= 1 ; i --) {
		int l = 1 , r = (n - pos + 1) , mid , ans ;
		while (l <= r) {
			mid = (l + r) >> 1 ;
			
			bool flag = 0 ;
			for (int p = 0 ; p < 26 ; p ++) {
				pii y = GetVal(g[mp[i][p]] , h[mp[i][p]] , i , i + mid - 1) ;
				pii m = GetVal(g[mp[pos][p]] , h[mp[pos][p]] , pos , pos + mid - 1) ;
				
				if (y != m) {
					flag = 1 ;
					break ;
				}
			}
			
			if (flag) {
				r = mid - 1 ;
			}
			else {
				ans = mid ;
				l = mid + 1 ;
			}
		}
		
		if (ans == n - pos + 1) {
			pos = i ;
			continue ;
		}
		
		int val1 ;
		int val2 ;
		for (int j = 0 ; j < 26 ; j ++) {
			if (mp[pos][j] == str[pos + ans] - 'a') {
				val1 = j ;
			}
			if (mp[i][j] == str[i + ans] - 'a') {
				val2 = j ;
			}
		}
		
		if (val1 > val2) {
			pos = i ;
		}
	}
	
	int i = pos ;
	memset(num , -1 , sizeof(num)) ;
	now = 25 ;
	
	for (int j = i ; j <= n ; j ++) {
		if (num[str[j] - 'a'] == -1) {
			num[str[j] - 'a'] = now -- ;
		}
		cout << (char)(num[str[j] - 'a'] + 'a') ;
	}
	
	cout << "\n" ;
}

signed main() {
	//freopen("str.in" , "r" , stdin) ;
	//freopen("str.out" , "w" , stdout) ;

	ios::sync_with_stdio(0) ;
	cin.tie(0) ;
	cout.tie(0) ;
	
	BASE1[0] = 1 ;
	for (int i = 1 ; i <= 100000 ; i ++) {
		BASE1[i] = BASE1[i - 1] + BASE1[i - 1] ;
		if (BASE1[i] >= 998244353)	BASE1[i] -= 998244353 ;
	}
	
	BASE2[0] = 1 ;
	for (int i = 1 ; i <= 100000 ; i ++) {
		BASE2[i] = BASE2[i - 1] + BASE2[i - 1] ;
		if (BASE2[i] >= 1000000007)	BASE2[i] -= 1000000007 ;
	}
	
	//int t ;
	//cin >> t ;
	//while (t--) {
		solve() ;
	//}

	return 0 ;
}

```

---

### 题解 2：Permutation of Length 26

- 作者：Mier_Samuelle（UID 883170）
- 发布时间：2026-07-30 16:58
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/j8ega1p5

将原串 $s$ 拆分为 $26$ 个 01 串，其中第 $i$ 个 01 串的第 $j$ 位为 $1$ 当且仅当 $s_j=i$，并预处理它们的哈希值。

从后往前遍历 $s$ 的所有后缀 $[i,n]$，维护一个 $\text{ord}$ 数组，记录 $s_i$ 后面 $26$ 种字符的出现顺序，以及一个 $\text{rnk}$ 数组，为 $\text{ord}$ 的逆映射。扫到 $s_i$ 时，就用类似插入排序的方法把它提到 $\text{ord}$ 数组的开头，并更新 $\text{rnk}$。

然后，需要比较 $[i,n]$ 与当前记录的最优后缀的字典序，可以用二分，找到两个后缀映射后的第一个不同位，比较一下这一位上的字符在它所属的后缀中的出现次序，显然次序越靠前，映射后的字典序越大。二分检查的时候，需要遍历 $\text{ord}$ 数组，比较两个后缀中每种次序相同的字符在待检查的区间中的哈希值是否相等。复杂度 $O(n \log n \cdot w)$，其中 $w$ 为字符集大小。

:::success[Code]{open}

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int MAXN = 1e5 + 10;
const int MOD = 1e9 + 7, base = 233;
string s;
int pb[MAXN], ord[MAXN][27], rnk[MAXN][27], n;
struct Hash{
	int f[MAXN];
	void init(string x){
		for (int i = 1; i <= n; i++){
			f[i] = (f[i - 1] * base % MOD + x[i] - '0') % MOD;
		}
		return;
	}
	int get_hash(int l, int r){
		if (l > r){
			return 0;
		}
		return (f[r] - f[l - 1] * pb[r - l + 1] % MOD + MOD) % MOD;
	}
}hs[30];
bool check(int idx, int i, int len){
	for (int j = 0; j <= 25; j++){
		if (hs[ord[idx][j]].get_hash(idx, idx + len - 1) != hs[ord[i][j]].get_hash(i, i + len - 1)){
			return false;
		}
	}
	return true;
}
void solve(){
	cin >> s;
	n = s.size();
	s = " " + s;
	for (int i = 0; i <= 26; i++){
		string x = " ";
		for (int j = 1; j <= n; j++){
			x += ((s[j] - 'a' == i) ? '1' : '0');
		}
		hs[i].init(x);
	}
	for (int i = 1; i <= n; i++){
		for (int j = 0; j <= 25; j++){
			ord[i][j] = rnk[i][j] = 26;
		}
	}
	int idx = n, cur = 0;
	ord[n][cur] = s[n] - 'a';
	rnk[n][s[n] - 'a'] = cur++;
	for (int i = n - 1; i >= 1; i--){
		int c = s[i] - 'a';
		for (int j = 0; j <= 25; j++){
			ord[i][j] = ord[i + 1][j];
			rnk[i][j] = rnk[i + 1][j];
		}
		if (rnk[i][c] == 26){
			ord[i][cur] = c;
			rnk[i][c] = cur++;
		}
		for (int j = rnk[i][c]; j >= 1; j--){
			ord[i][j] = ord[i][j - 1];
		}
		ord[i][0] = c;
		for (int j = 0; j <= 25; j++){
			rnk[i][ord[i][j]] = j;
		}
		int l = 0, r = n - idx + 1;
		while (r - l > 3){
			int mid = (l + r) >> 1;
			if (check(idx, i, mid)){
				l = mid;
			}
			else{
				r = mid;
			}
		}
		int res = 0;
		for (int j = r; j >= l; j--){
			if (check(idx, i, j)){
				res = j;
				break;
			}
		}
		if (res == n - idx + 1){
			idx = i;
		}
		if (rnk[idx][s[idx + res] - 'a'] > rnk[i][s[i + res] - 'a']){
			idx = i;
		}
	}
	for (int i = idx; i <= n; i++){
		cout << (char)('z' - rnk[idx][s[i] - 'a']);
	}
	cout << "\n";
	return;
}
signed main(){
	freopen("str.in", "r", stdin);
	freopen("str.out", "w", stdout);
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	pb[0] = 1;
	for (int i = 1; i <= 100000; i++){
		pb[i] = pb[i - 1] * base % MOD;
	}
	int t;
	cin >> t;
	while (t--){
		solve();
	}
	return 0;
}
```

:::

---

