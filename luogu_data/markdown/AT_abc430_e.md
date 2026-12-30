# AT_abc430_e [ABC430E] Shift String

- 难度：提高+/省选−（difficulty=4）
- 标签：哈希 hashing, KMP 算法
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc430_e

## 题目描述

给定等长的字符串 $A$ 和 $B$，它们仅由字符 `0` 和 `1` 组成。

你可以对 $A$ 执行如下操作任意次：

- 将 $A$ 的第一个字符移到末尾。

请你求出将 $A$ 变为 $B$ 所需的最少操作次数。如果无论怎样操作都无法将 $A$ 变为 $B$，请输出 $-1$。

共有 $T$ 组测试用例，请为每组测试用例求解答案。

## 输入格式

输入由标准输入给出，格式如下：

> $T$

接下来的 $T$ 行，每行包含两个字符串 $A$ 和 $B$。

## 输出格式

输出共 $T$ 行。

第 $i$ 行输出第 $i$ 个测试用例的答案。

## 样例

### 样例输入 #1

```text
5
1010001
1000110
000
111
01010
01010
0101
0011
100001101110000001010110110001
101100011000011011100000010101
```

### 样例输出 #1

```text
2
-1
0
-1
22
```

## 提示

### 样例解释 1

该输入包含五组测试用例。

- 对于第一个测试用例，$A = $ `1010001`，$B = $ `1000110`。
    - 对 $A$ 执行两次操作后，$A$ 依次变为 `1010001` $\rightarrow$ `0100011` $\rightarrow$ `1000110`，此时 $A=B$。
- 对于第二个测试用例，无论怎样操作，也无法将 `000` 变为 `111`。
- 对于第三个测试用例，$A$ 一开始就等于 $B$。

### 数据范围

- $1 \leq T \leq 10000$
- $A$ 和 $B$ 均为只包含字符 `0` 和 `1` 的字符串。
- $2 \leq |A| = |B| \leq 10^6$
- 对于所有测试用例，$\sum |A| \leq 10^6$。

由 ChatGPT 5 翻译

## 题解（共 13 篇，已抓取 13 篇）

### 题解 1：题解：AT_abc430_e [ABC430E] Shift String

- 作者：Sum_Fpy（UID 1436148）
- 发布时间：2025-11-20 19:24
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/ye5tr084

模拟一遍，可以得知能将 $A$ 字符数组扩大一倍，因为你怎么操作，形成的方案数只有那 $|A|$ 个，那么若有解，$B$ 一定在这个扩大的字符串里。于是一眼看出 KMP 算法，求出 $B$ 在扩大串中第一次出现的位置 $i$，答案就是 $i-|B|$，注意多测清空别用 memset，血的教训。

#### **代码**
```cpp
#include<bits/stdc++.h>
#define ll long long
#define R register
#define il inline
using namespace std;
#define rep(x,l,r) for(R int x=l;x<=r;++x)
#define per(x,l,r) for(R int x=l;x>=r;--x)
#define inf INT_MAX
#define linf LLONG_MAX
#define N 2000010
il ll read() {
	ll k=0,f=1;char c=getchar();
	while(c<'0'||c>'9') {if(c=='-') f=-1;c=getchar();}
	while(c>='0'&&c<='9') {k=(k<<1)+(k<<3)+(c^48);c=getchar();}return f*k;
}char s1[N],s2[N];
int n,m,nxt[N],f[N],j;
int main() {
	int T=read();
	while(T--){
		scanf("%s",s1+1);scanf("%s",s2+1);
		int n=strlen(s1+1),m=strlen(s2+1);
		rep(i,n+1,2*n) s1[i]=s1[i-n];
		n*=2;
		rep(i,1,m) nxt[i]=0; 
		nxt[1]=j=0;
		rep(i,2,m){
			while(j>0&&s2[i]!=s2[j+1]) j=nxt[j];
			if(s2[i]==s2[j+1]) j++;
			nxt[i]=j;
		}
	    j=0;bool bo=0;
	    rep(i,1,n){
	    	while(j>0&&(j==m||s1[i]!=s2[j+1])) j=nxt[j];
	    	if(s1[i]==s2[j+1]) j++;
	    	f[i]=j;
	    	if(f[i]==m){
	    		bo=1;
	    		printf("%d\n",i-m);
	    		break;
			}
		}if(!bo) puts("-1");
	}return 0;
}

```

---

### 题解 2：题解：AT_abc430_e [ABC430E] Shift String

- 作者：hjyowl（UID 807041）
- 发布时间：2025-11-20 22:59
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/z89f6rt1

疑似 KMP 求 border 板子题？

循环节移动嘛，多多少少是一个字符串题。

然后考虑吧，哈希在这个题中肯定能用，但是为了防止出题人卡最好能用其他的用其他的。

trie 也肯定不可能用来做这个题，那也就只能考虑 KMP 了。

注意到是一个关于 border 的问题，首先先把原串复制两遍然后来找匹配子串即可。

然后注意 KMP 的失配不要写错就行了。

### 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
namespace hjyowl {
const int N = 1000010;
long long x[N];
int nxt[N];
int main() {
    ios::sync_with_stdio(false);
    cin.tie(0);
    int T;
    cin >> T;
    while (T--) {
        string a, b;
        cin >> a >> b;
        int n = (int)a.size();
        for (int i = 1, j = 0; i < n; i++) {
            while (j && b[i] != b[j]) {
                j = nxt[j - 1];
            }
            if (b[i] == b[j]) {
                j++;
            }
            nxt[i] = j;
        }
        int res = -1;
        for (int i = 0, j = 0; i < 2 * n; i++) {
            while (j && a[i % n] != b[j]) {
                j = nxt[j - 1];
            }
            if (a[i % n] == b[j]) {
                j++;
            }
            if (j == n) {
                res = i - n + 1;
                break;
            }
        }
        cout << res << "\n";
    }
    return 0;
}
}  // namespace hjyowl
int main() { return hjyowl::main(); }
```

---

### 题解 3：题解：AT_abc430_e [ABC430E] Shift String

- 作者：nnh915（UID 1082587）
- 发布时间：2025-11-17 21:31
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ptsyv64x

一道比较经典的哈希模板题。

题意是给出两个字符串 $a$ 和 $b$，问最小的 $i$，将 $a$ 的前 $i$ 个字符串移到末尾，使得 $a = b$。若无解输出 $-1$。

运用经典的“断环成链”的方法，可以将 $a$ 复制一遍到末尾，然后在 $O(len)$ 的时间分别预处理 $a$ 和 $b$ 的前缀哈希值，并且在 $O(1)$ 查询每一段区间内的哈希值。

最常见的字符串哈希是由多项式来进行解决的（具体详见 https://oi-wiki.org/string/hash/ ）。设 $P$ 为模数，可以先预处理出 $P^i$ 的值，然后通过 $O(len)$ 的之间复杂度求出所有前缀的哈希值 $h_i$。

类比数列求和使用前缀和的思想，若要求 $s[l...r]$ 的哈希值，我们可以通过使用 $h_r$ 和 $h_{l-1}$ 来计算得出。

![](https://cdn.luogu.com.cn/upload/image_hosting/i1jy9unx.png)

我们只需将 $h_{l-1}$ 乘上 $P^{r-l+1}$ 即可，再用 $h_r$ 减去即可。
所以 $h(s[l...r]) = h_r - h_{l-1} \times P^{r-l+1}$，在 $O(1)$ 的时间复杂度求出。

由于判断字符串是否相同，只需判断其哈希值是否相等，所以只需从前向后，逐一比对 $a$ 中长度为 $len$ 的子串和 $b$ 即可。

代码：
```cpp
#include<bits/stdc++.h>
#define ull unsigned long long
using namespace std;

const int maxn=1e6+5;
const int P=19260817;
int t;
string a,b;
ull h1[maxn],p1[maxn],h2[maxn],p2[maxn];

ull get1(int l,int r){
	return h1[r]-h1[l-1]*p1[r-l+1];
}
ull get2(int l,int r){
	return h2[r]-h2[l-1]*p2[r-l+1];
}
int main(){
	scanf("%d",&t);
	while(t--){
		cin>>a>>b;
		int len=a.size();
		a=" "+a+a,b=" "+b;
		p1[0]=1; // 预处理前缀哈希值
		for(int i=1;i<=len;i++){
			h1[i]=h1[i-1]*P+(b[i]=='0'?0:1);
			p1[i]=p1[i-1]*P;
		}
		p2[0]=1;
		for(int i=1;i<=2*len;i++){
			h2[i]=h2[i-1]*P+(a[i]=='0'?0:1);
			p2[i]=p2[i-1]*P;
		}
		int ans=-1;
		for(int i=1;i<=len;i++){
			if(get2(i,len+i-1)==get1(1,len)){ // 逐一判断哈希值
				ans=i-1;
				break;
			}
		}
		printf("%d\n",ans);
	}
	return 0;
}
```

---

### 题解 4：题解：AT_abc430_e [ABC430E] Shift String

- 作者：ds_SegmentTree（UID 748015）
- 发布时间：2025-11-18 18:59
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/k9nbqttp

看到循环，想到将循环转换为链上操作，题目转化为将字符串 $A$ 复制两遍后求字符串 $B$ 在这个复制后的字符串中的第一次出现位置 $-1$，KMP 可以求解。

::::success[AC 代码]
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=2e6+10;
int n,m,nt[N];
char s[N],t[N];
void solve(){
	scanf("%s%s",s,t);n=strlen(s),m=strlen(t);nt[0]=-1;
	for(int i=0;i<n;i++) s[i+n]=s[i];
	n+=n;
	for(int i=0,j=-1;i<=m;i=i){
		if(j<0||t[i]==t[j]) i++,j++,nt[i]=j;
		else j=nt[j];
	}
	for(int i=0,j=0;i<n;i++){
		while(j>0&&s[i]!=t[j]) j=nt[j];
		if(s[i]==t[j]) j++;
		if(j==m){printf("%d\n",i-j+1);return;}
	}
	printf("-1\n");
}
signed main(){
	int T;scanf("%d",&T);
	while(T--) solve();
	return 0;
}    
```
::::

---

### 题解 5：题解：AT_abc430_e [ABC430E] Shift String

- 作者：Kethle_Vin（UID 1431410）
- 发布时间：2025-11-18 23:47
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/3odqhztm

# 题目大意
给定两个字符串 $A$ 和 $B$，求通过将 $A$ 的首字符移动至末尾的方式使 $A$ 变成 $B$ 的最小操作数。
# 解题
发现对 $A$ 的操作是把 $A$ 看成了一个环，直接破环成链，直接将 $A$ 复制一遍再套用 KMP 模板，答案就是 $B$ 在 $A$ 中第一次出现的位置。
# 代码
```cpp
#include<bits/stdc++.h>
#define re ree()
#define debug(x) cout<<'\n'<<#x<<':'<<x<<'\n';
using namespace std;
int nxt[1000010],ans;
int la,lb,j;
string a,b;
int main()
{
	int t;
	cin>>t;
	while(t--)
	{
		ans=0;
		int bo=0;
		cin>>a;
		cin>>b;
		la=a.size()*2;
		lb=b.size();
		a='#'+a+a;
		b='#'+b;
		//la*=2;
		//cout<<"A"<<a<<'\n';
		for(int i=0;i<=lb;i++)
		{
			nxt[i]=0;
		}
		j=0;
		for(int i=2;i<=lb;i++)
		{
			while(j&&b[i]!=b[j+1])
			{
				j=nxt[j];
			}
			if(b[j+1]==b[i])
			{
				j++;
			}
			nxt[i]=j;
		}
		j=0;
		for(int i=1;i<=la;i++)
		{
			while(j&&(a[i]!=b[j+1]))
			{
				j=nxt[j];
			}
			if(a[i]==b[j+1])
			{
				j++;
			}
			if(j==lb)
			{
				ans=i-lb;
				bo=1;
				break;
			}
		}
		if(bo)
		printf("%d\n",ans);
		else
		puts("-1");
	}
	
	return 0;
}
```

---

### 题解 6：题解：AT_abc430_e [ABC430E] Shift String

- 作者：Tomwsc（UID 1418967）
- 发布时间：2025-11-16 17:11
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5jic9xku

这一场怎么这么水……

## 思路

哈希板子啊！对两个字符串各做一遍哈希，然后在第一个字符串中枚举操作完的起始位置。此时，第一个字符串被分成了两部分，于是将第二个也按对应的长度分成两个部分，分别判断一下哈希值是否相等即可。贪心的，第一个枚举到相等的部分一定需要的操作次数最少，直接输出即可。

时间复杂度：$O(n)$。

## 代码

自然溢出单哈希跑过去了。

::::success[Code]
```cpp
#include <bits/stdc++.h>
using namespace std;

using ll = long long;
using ld = long double;
using ull = unsigned long long;
using i128 = __int128;

using PII = pair<int, int>;
using PLL = pair<ll, ll>;

constexpr ll inf = (1ll << 62);
constexpr int N = 1e6 + 1, p = 31;

vector<ull> poww(N);

mt19937_64 rnd(chrono::system_clock::now().time_since_epoch().count());

void solve() {
	string a, b;
	cin >> a >> b;
	int n = a.length();
	array<vector<ull>, 2> h;
	h[0].resize(n);
	h[1].resize(n);
	vector<ull> d(2);
	d[0] = rnd();
	d[1] = rnd();
	for (int i = 0; i < n; i++) {
		int x = a[i] - '0', y = b[i] - '0';
		h[0][i] = (!i ? 0 : h[0][i - 1]) * p + d[x];
		h[1][i] = (!i ? 0 : h[1][i - 1]) * p + d[y];
	}

	auto get = [&](int x, int l, int r) -> ull {
		return h[x][r] - (!l ? 0 : h[x][l - 1]) * poww[r - l + 1];
	};

	if (h[0][n - 1] == h[1][n - 1]) {
		cout << "0\n";
		return;
	}
	for (int i = 0; i < n - 1; i++) {
		ull ax = get(0, 0, i), ay = get(0, i + 1, n - 1);
		ull bx = get(1, 0, n - 2 - i), by = get(1, n - i - 1, n - 1);
		if (ay == bx && ax == by) {
			cout << i + 1 << "\n";
			return;
		}
	}
	cout << "-1\n";
}
/*
only need hash
*/

int main() {
	poww[0] = 1;
	for (int i = 1; i < N; i++) {
		poww[i] = poww[i - 1] * p;
	}
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	int t = 1;
	cin >> t;
	while (t--) {
		solve();
	}
	return 0;
}
```
::::

---

### 题解 7：题解：AT_abc430_e [ABC430E] Shift String

- 作者：guoguo160（UID 1128559）
- 发布时间：2025-11-12 22:30
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/1535n6fw

# AT_abc430_e[ABC430E] Shift String 题解

## 题意

有两个字符串，问你把第一个字符串轮换多少次能使得两个字符串匹配。

## 正文

感觉比较好想。

首先，我们把可以轮换的字符串整体复制两边，这样就可以完美处理轮换的问题。

每一种轮换现在就是一个新字符串里面的区间。

然后相当于在这个新的字符串里面寻找第二个字符串。

![image](https://cdn.luogu.com.cn/upload/image_hosting/e4e5fv8a.png)

就可以使用 KMP 算法或者是哈希方法。

KMP 会比哈希快一点，因为哈希需要取模。

时间复杂度 $O(n+m)$，$n$，$m$ 分别指的是两个字符串的长度。

## 代码

```cpp
#include <bits/stdc++.h>

#define int long long

using namespace std;

const int N = 2e6 + 10;

int n, m;
int a[N];
int b[N];
int nxt[N];

void readin() {
	string A, B;
	cin >> A >> B;
	n = A.length();
	for (int i = 1;i <= n * 2;++i) {
		a[i] = A[(i - 1) % n] - '0';
	}
	n *= 2;
	m = B.length();
	for (int i = 1;i <= m;i++) {
		b[i] = B[i - 1] - '0';
	}
}

void pre_kmp() {
	int j = 0;
	for (int i = 2;i <= m;++i) {
		while (j && b[j + 1] != b[i]) {
			j = nxt[j];
		}
		if (b[j + 1] == b[i]) {
			j++;
		}
		nxt[i] = j;
	}
}

int match() {
	int j = 0;
	for (int i = 1;i <= n;++i) {
		while (j && b[j + 1] != a[i]) {
			j = nxt[j];
		}
		if (b[j + 1] == a[i]) {
			j++;
		}
		if (j == m) {
			return i - j;
		}
	}
	return -1;
}

signed main() {
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	int T;
	cin >> T;
	while (T--) {
		readin();
		pre_kmp();
		cout << match() << "\n";
	}
	return 0;
}
```

---

### 题解 8：题解：AT_abc430_e [ABC430E] Shift String

- 作者：lzbzl（UID 973789）
- 发布时间：2025-11-18 10:57
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/al5eq5on

### E Shift String

#### 题意
给定两个长度相同的字符串 $a$ 和 $b$，每次操作可以将 $a$ 的第一个字符移动到最后一个，问将 $a$ 变成 $b$ 的最小代价，若不能则输出 $-1$。

#### 思路
直接出 kmp 板子题啊？那还说啥了，分我直接拿了。

将第一个字符移动到最后一个，就相当于是一个环，就相当于在环上查找字符串，若 $a$ 可以变成 $b$ 的话，则最小代价一定不会大于 $a$ 的长度 $n$。我们破环成链，在链上查找是否存在 $b$ 即可。kmp 可以解决该问题。

代码：
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;

const int N=1e6+5;

int T,n,m;

string a,b;

int nxt[N];

void getnxt()
{
    int t1=0,t2=-1;
    nxt[0]=-1;
    while(t1<m)
    {
        if(t2==-1 || b[t1]==b[t2])nxt[++t1]=++t2;
        else t2=nxt[t2];
    }
}

void f()
{
    int t1=0,t2=0;
    while(t1<n)
    {
        if(t2==-1 || a[t1]==b[t2])t1++,t2++;
        else t2=nxt[t2];
        if(t2==m){cout<<t1-n/2<<"\n";break;}
    }
    if(t2!=m)cout<<"-1\n";
}

signed main()
{
    ios::sync_with_stdio(false);
    cin.tie(0),cout.tie(0);
    cin>>T;
    while(T--)
    {
        cin>>a>>b;
        a=a+a;
        n=a.size(),m=b.size();
        getnxt();
        f();
    }
    
    return 0;
}
```

---

### 题解 9：题解：AT_abc430_e [ABC430E] Shift String

- 作者：CSPAK_Zhangxiuqi0011（UID 678447）
- 发布时间：2025-11-18 04:39
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/eqxbepgx

## 前置芝士
KMP。
## 题意简述
给定两个长度相同的字符串 $a,b$，长度均小于等于 $10^6$。每次操作可以把 $a$ 的第一个字符移到最后，求至少多少次操作才可以让两个字符串相同。无解输出 $-1$。$t$ 组数据。  
数据保证：$1\le t \le 10000$，字符串 $a$ 的长度总和不超过 $10^6$。
## 思路  
其实就相当于字符串 $a$ 是一个环，问要旋转多少次才能让两个字符串相同。  
那么很容易想到破环为链，把 $a$ 数组复制一遍放在后面。  
然后就是一个字符串匹配问题，就可以直接用 KMP 板子了。  
## Code
**不要忘了初始化！不要用 `memset` 初始化！**  
[AC 记录](https://atcoder.jp/contests/abc430/submissions/71041053)
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
string a,b;
int nxt[1000005];
int work(){
	cin>>a>>b;
	int l1,l2,j;
	l1 = a.size()*2;
	l2 = b.size();
	a = " "+a+a;
	b = " "+b;
	j = 0;
	for(int i = 0;i<=l2;i++){
		nxt[i] = 0;
	}
	for(int i = 2;i<=l2;i++){
		while(j && b[j+1]!=b[i]){
			j = nxt[j];
		}
		if(b[j+1] == b[i]){
			j++;
		}
		nxt[i] = j;
	}
	j = 0;
	for(int i = 1;i<=l1;i++){
		while(j && b[j+1]!=a[i]){
			j = nxt[j];
		}
		if(b[j+1] == a[i]){
			j++;
		}
		if(j == l2){
			return i-l2;
		}
	}
	return -1;
} 
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	int t;
	cin>>t;
	while(t--){
		cout<<work()<<"\n";
	}
	return 0;
}
```

---

### 题解 10：题解：AT_abc430_e [ABC430E] Shift String

- 作者：New_Void（UID 1048576）
- 发布时间：2025-11-18 00:36
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qvq2iey7

## [AT_abc430_e [ABC430E] Shift String](https://www.luogu.com.cn/problem/AT_abc430_e)


### 思路

首先，他让我们求把 $A$ 变成 $B$ 的最少操作次数，那我们可以发现，它的操作只是将第一个放到末尾，那这样不就是裸的字符串匹配吗，所以我们先破环成链，然后套 KMP 即可。

### Code

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int N=2e6+10;
int kmp[N],la,lb,j;
char a[N],b[N];
void solve(){
    string s1,s2;cin>>s1>>s2;
    la=s1.size(),lb=s2.size();
    for (int i=0;i<s1.size();i++) a[i+1]=s1[i];
    for (int i=0;i<s2.size();i++) b[i+1]=s2[i];
    int cnta0=0,cnta1=0,cntb0=0,cntb1=0;
    for (int i=1;i<=la;i++){
        if (a[i]=='0') cnta0++;
        else cnta1++;
    }
    for (int i=1;i<=lb;i++){
        if (b[i]=='0') cntb0++;
        else cntb1++;
    }
    if (cnta1!=cntb1 || cnta0!=cntb0){
        cout<<-1<<endl;
        return ;
    }
    j=0,kmp[1]=0;
    for (int i=2;i<=lb;i++){
        while (j!=0 && b[i]!=b[j+1]) j=kmp[j];
        if (b[j+1]==b[i]) j++;
        kmp[i]=j;
    }
    for (int i=la+1;i<=2*la;i++) a[i]=a[i-la];
    j=0;
    for (int i=1;i<=2*la;i++){
        while (j>0 && b[j+1]!=a[i]) j=kmp[j];
        if (b[j+1]==a[i]) j++;
        if (j==lb){
            cout<<i-j<<endl;
            return ;
        }
    }
    cout<<-1<<endl;
}
signed main(){
    int T;cin>>T;
    while (T--) solve();
    return 0;
}

```

---

### 题解 11：题解：AT_abc430_e [ABC429E] Shift String

- 作者：Exscallop64_（UID 732034）
- 发布时间：2025-11-04 20:15
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/wme0m3i6

## 题目简述

$T$ 组数据，每次给定两个 01 字符串 $A$ 和 $B$，求最小的操作次数使得 $A = B$，若不能则输出 $-1$，一次操作为：

+ 删除 $A$ 的开头元素，将其插入至 $A$ 末尾。

## 思路

不妨断环成链，令 $S = A + A$，则是在 $S$ 中找到第一个 $B$ 出现的位置，KMP 或哈希都行，复杂度均为 $O(\sum \vert S \vert)$。

```cpp
#include<bits/stdc++.h>

using namespace std;
using ll = long long;
using pii = pair<int, int>;

const int MAXN = 3e6 + 5;

int n, nxt[MAXN];
string a, b;

void Solve(){
  cin >> a >> b;
  n = a.size();
  string s = b + "#" + a + a;
  for(int i = 1; i < s.size(); i++){
  	int j = nxt[i - 1];
  	for(; j && s[i] != s[j]; j = nxt[j - 1]);
  	nxt[i] = s[i] == s[j] ? j + 1 : 0;
  }
  for(int i = n; i < s.size(); i++){
  	if(nxt[i] == n){
  	  cout << i - (n << 1) << '\n';
	  return;	
	}
  }
  cout << -1 << '\n';
}

int main(){
  ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
  int T; for(cin >> T; T; Solve(), T--);  
  return 0;
}
``````

---

### 题解 12：题解：AT_abc430_e [ABC430E] Shift String

- 作者：AKCoder（UID 1753377）
- 发布时间：2025-11-15 17:57
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ao9psyfh

**题意**：给定字符串 $A$ 和 $B$，每次删除第一个字符并放在末尾，求要操作多少次使得 $A$ 等于 $B$。

---

**思路零**：每次删除末尾并添加到开头，再统计答案，显然无法接受！

时间复杂度：$O(|A|^2)$

---

**思路一**：枚举端点 $k$，看看字符串分段后拼接起来是否相同。

可是，拼接分段操作也是 $O(|A|)$ 的，也无法在指定的时间复杂度下通过本题。

---

**思路二**：在思路一的基础上，想想如何快速求区间字符串问题？

对了，字符串哈希！！！

字符串哈希可以在 $O(|A|)$ 的预处理下，$O(1)$ 求得区间的哈希值。

> 关于哈希的问题：只要是哈希，就总有数据来卡你。所以，此题可以用多哈希把冲突概率降低！

---

**代码**：

```cpp
PII get_a(int l, int r) {
	int t1 = 1LL * h1_a[l - 1] * power1[r - l + 1] % P1;
	int v1 = 1LL * (h1_a[r] - t1 + P1) % P1;
	int t2 = 1LL * h2_a[l - 1] * power2[r - l + 1] % P2;
	int v2 = 1LL * (h2_a[r] - t2 + P2) % P2;
	return {v1, v2};
}

PII get_b(int l, int r) {
	int t1 = 1LL * h1_b[l - 1] * power1[r - l + 1] % P1;
	int v1 = 1LL * (h1_b[r] - t1 + P1) % P1;
	int t2 = 1LL * h2_b[l - 1] * power2[r - l + 1] % P2;
	int v2 = 1LL * (h2_b[r] - t2 + P2) % P2;
	return {v1, v2};
}

void solve() {
	scanf("%s%s", a + 1, b + 1);
	int n = strlen(a + 1), m = strlen(b + 1);
	h1_a[0] = h2_a[0] = h1_b[0] = h2_b[0] = 0;
	rep(i, 1, n) {
		h1_a[i] = (1LL * h1_a[i - 1] * base1) % P1 + (a[i] - '0' + 1) % P1;
		h2_a[i] = (1LL * h2_a[i - 1] * base2) % P2 + (a[i] - '0' + 1) % P2;
		h1_b[i] = (1LL * h1_b[i - 1] * base1) % P1 + (b[i] - '0' + 1) % P1;
		h2_b[i] = (1LL * h2_b[i - 1] * base2) % P2 + (b[i] - '0' + 1) % P2;
	}
	int ans = inf;
	for (int i = 1; i <= n; i++) {
		auto part1_a = get_a(i, n);
		auto part1_b = get_b(1, n - i + 1);
		auto part2_a = get_a(1, i - 1);
		auto part2_b = get_b(n - i + 2, n);
		if (part1_a == part1_b && part2_a == part2_b) {
			ans = min(ans, i - 1);
		}
	}
	if (ans == inf)
		printf("-1\n");
	else
		printf("%d\n", ans);
}
```

> 注：此题也可以用 扩展 KMP / exKMP（Z 函数）哦！

---

### 题解 13：题解：AT_abc430_e [ABC430E] Shift String

- 作者：Unac_Zhou（UID 642011）
- 发布时间：2025-11-15 23:13
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8p4qs5ho

破环为链。

显然考虑字符串 $A+A$ 和 $B$ 有多少个匹配。

Hash 或 KMP 即可。官方用了个 Z 函数，干什么。

:::info[注]
字符串加法指前面的字符串拼接后面的字符串。
:::

---

