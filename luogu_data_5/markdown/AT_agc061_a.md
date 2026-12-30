# AT_agc061_a [AGC061A] Long Shuffle

- 难度：提高+/省选−（difficulty=5）
- 标签：组合数学
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_agc061_a

## 题目描述

有一个数组 $A_1,\ \ldots,\ A_N$，初始时对于所有 $i$，都有 $A_i = i$。定义操作 $\mathrm{shuffle}(L,\ R)$ 如下：

- 如果 $R = L + 1$，则交换 $A_L$ 和 $A_R$ 的值，然后结束操作。
- 否则，先执行 $\mathrm{shuffle}(L,\ R - 1)$，再执行 $\mathrm{shuffle}(L + 1,\ R)$。

现在要执行一次 $\mathrm{shuffle}(1,\ N)$。请输出操作结束后 $A_K$ 的值。

对于每个输入文件，需要解答 $T$ 个测试用例。

## 输入格式

输入从标准输入读入，格式如下：

> $T$  
> $case_1$  
> $case_2$  
> $\vdots$  
> $case_T$

每个测试用例格式如下：

> $N\ K$

## 输出格式

输出共 $T$ 行。第 $i$ 行输出第 $i$ 个测试用例的答案。

## 样例

### 样例输入 #1

```text
7
2 1
2 2
5 1
5 2
5 3
5 4
5 5
```

### 样例输出 #1

```text
2
1
2
4
1
5
3
```

## 提示

### 数据范围

- $1 \leq T \leq 1000$
- $2 \leq N \leq 10^{18}$
- $1 \leq K \leq N$

### 样例解释 1

当 $N=2$ 时，执行如下操作得到 $A=(2,1)$。
- 执行 $\mathrm{shuffle}(1,2)$，交换 $A_1$ 和 $A_2$。

当 $N=5$ 时，执行如下操作得到 $A=(2,4,1,5,3)$。
- 执行 $\mathrm{shuffle}(1,5)$。
- 执行 $\mathrm{shuffle}(1,4)$。
- 执行 $\mathrm{shuffle}(1,3)$。
- $\vdots$
- 执行 $\mathrm{shuffle}(2,4)$。
- $\vdots$
- 执行 $\mathrm{shuffle}(2,5)$。
- 执行 $\mathrm{shuffle}(2,4)$。
- $\vdots$
- 执行 $\mathrm{shuffle}(3,5)$。
- $\vdots$

由 ChatGPT 4.1 翻译

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：题解：AT_agc061_a [AGC061A] Long Shuffle

- 作者：Colinxu2020（UID 579631）
- 发布时间：2025-11-22 17:00
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/xz61x3nb

# 题意

有一个初始为 $a_i=i$ 的长度为 $n$ 的序列 $a$。定义一次在区间 $[l,r]$ 上的操作是指，如果 $r-l=1$，那么交换 $a_l$ 和 $a_r$，否则先对 $[l,r-1]$ 操作一次，再对 $[l+1,r]$ 操作一次。现对 $[1,n]$ 操作一次，求操作后 $a_k$ 的值。

$n,k \leq 10^{18}$

# 题解

不妨首先观察一下 $n$ 较小时操作前后 $a$ 序列的变化：

$$
[a_1,a_2] \Rightarrow [a_2,a_1]\\
[a_1,a_2,a_3] \Rightarrow [a_2,a_3,a_1]\\
[a_1,a_2,a_3,a_4] \Rightarrow [a_2,a_1,a_4,a_3]\\
[a_1,a_2,a_3,a_4,a_5] \Rightarrow [a_2,a_4,a_1,a_5,a_3]\\
[a_1,a_2,a_3,a_4,a_5,a_6] \Rightarrow [a_2,a_1,a_3,a_4,a_6,a_5] \\
[a_1,a_2,a_3,a_4,a_5,a_6,a_7] \Rightarrow [a_2,a_3,a_1,a_4,a_6,a_7,a_5]
$$

看起来当 $n$ 是奇数的时候没有什么规律，但当 $n$ 是偶数的时候，只有相邻两项**可能**被交换，考虑对此结论加以证明。

首先的，我们证明当 $n$ 是偶数时，一次操作是自反的，考虑归纳证明，$n=2$ 时显然正确，当我们已知当 $n'=n-2$ 时这个结论成立，则在 $[1,n]$ 操作，等价于对 $[1,n-1]$ 操作后再对 $[2,n]$ 操作，这又等价于先对 $[1,n-2]$ 操作，再对 $[2,n-1]$ 操作，然后是 $[2,n-1]$，最后是 $[3,n]$，由归纳已知条件得，中间两步可以消去，而且第一步和第四步都是自反的，因此再进行一次操作时，所有操作都会被消去，证毕。~~不知为何，很多题解不加证明的使用了这个结论，或是做了循环论证。~~

那么我们考虑归纳的证明这个结论，同样的，$n=2$ 时一定是交换临项，考虑如果已知 $n-2$ 时该结论成立，证明结论成立，同样的，将 $[1,n]$ 操作拆成 $[1,n-2],[2,n-1],[2,n-1],[3,n]$ 由自反性消掉中间两项，考虑第一项和第四项之前的关系，对于 $[1,2],[n-1,n]$ 只被第一/二个操作影响了，由归纳假设得结论正确，对于 $[3,n-2]$ 同时被两次相邻项交换影响了，宏观上看还是只是相邻项交换，即可证明。

那么，我们只需要考虑一个数什么时候会被交换，设 $f_{i,j}$ 代表如果我们对 $[1,2 \times i]$ 操作，$2 \times j-1$ 和 $2 \times j$ 是否会被临项交换，则因为我们上面将 $[1,n]$ 的拆解，有 $f_{i,j}=f_{i-1,j-1} \oplus f_{i-1,j}$（不合法项视为 $0$），进一步的，可以视为 $f_{i,j}=(f_{i-1,j}+f_{i-1,j-1}) \bmod 2$，而这和组合数的递推式惊人的相似，因此，我们可以得到，$f_{i,j} = \binom{i-1}{j-1} \bmod 2$，我们考虑如何求出组合数模 $2$ 的结果。

在此提出一个结论，$\binom{n}{m} \bmod 2 = [n \& m=m]$，考虑对这个结论加以证明，对 $n,m$ 二进制分解，有 $n=\sum_{i \geq 0}2^i \times n_i,m=\sum_{i \geq 0}2^i \times m_i$，由 Lucas 定理可以得到 $\binom{n}{m}\equiv\prod_{i \geq 0}\binom{n_i}{m_i} \pmod 2$，因此 $\binom nm \equiv 1 \pmod 2$ 当且仅当 $\forall_{i \geq 0}\binom{n_i}{m_i} \equiv 1 \pmod 2$，而由于 $n_i,m_i \in \{0,1\}$，而 $\binom 10=\binom 11=\binom 00=1,\binom 01=0$，因此，当且仅当 $n_i=0,m_i=1$ 才有 $\binom nm\equiv 0 \pmod 2$，由此可得 $\binom nm \equiv 1 \pmod 2$ 的充要条件是，所有在 $n$ 中是 $0$ 的比特位，在 $m$ 中都是 $0$，也就是 $n \& m=m$。

综上所述，当 $n$ 是偶数时，我们通过上面给出的结论计算 $f_{\frac n 2,\lceil \frac{i}{2}\rceil}$ 的值，来决定是否要邻项交换，当 $n$ 是奇数时，按题意拆成两个 $n$ 是偶数的子问题即可。代码实现是简单的。

```cpp
#include<iostream>
using namespace std;

#define ll long long
const int maxn=1000+10;
int T; ll n,k;

ll solve(ll l, ll r, ll v){
    r-=l-1; v-=l-1;
    if(((r/2-1)&((v+1)/2-1))!=((v+1)/2-1))return v+l-1;
    if(v%2)v++;
    else v--;
    return v+l-1;
}

int main(){
    cin>>T;
    while(T--){
        cin>>n>>k;
        if(n%2)cout<<solve(1,n-1,solve(2,n,k))<<endl;
        else cout<<solve(1,n,k)<<endl;
    }
}
```

---

### 题解 2：题解：AT_agc061_a [AGC061A] Long Shuffle

- 作者：Jordan_Pan（UID 1002571）
- 发布时间：2025-08-20 22:58
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/bif1jfrf

## 0

妙妙题，不需要组合数性质的做法。

## 1

打个表发现对于 $n$ 为偶数的最后的数组，每个数要么不动，要么和旁边的一个数交换了。

这个操作是“可逆”的，也就是如果对一个相同的长度为偶数的区间操作了两次 shuffle，就相当于没有变化。

我们先只考虑 $n$ 为偶数的情况。我们把操作过程写出来：

$$
\text{shuffle}(l,r) \\
\text{shuffle}(l,r-1),\text{shuffle}(l+1,r) \\
\text{shuffle}(l,r-2),\color{red}\text{shuffle}(l+1,r-1),\text{shuffle}(l+1,r-1)\color{normal},\text{shuffle}(l+2,r)
$$

如果 $r-l+1$ 是偶数，那么对于中间的两个对区间 $[l+1,r-1]$ 的 shuffle 就成功被抵消了。

（也就是说，如果 $n$ 为偶数，那么它的最终序列是由两个 $n-2$ 的序列交叉拼成的，观察打出来的表，确实如此。）

进一步地，如果我们操作 $2^k$ 步，中间部分也会被全部抵消，只剩下两边的 $\text{shuffle}(l,r-2^k)$ 和 $\text{shuffle}(l+2^k,r)$。

考虑找到最大的不超过区间长度的 $2^k$，此时 $r-2^k<l+2^k$，也就是这两个 shuffle 的区间就不会相交。

而我们只需要求出一个特定下标的值，它只会出现在其中一个区间里，或者都不在！

对于前者，递归计算即可；对于后者，我们不会交换他，直接返回自己。

再来考虑 $n$ 为奇数的情况，发现就是两个偶数 $\text{shuffle}(l,r-1)$ 和 $\text{shuffle}(l+1,r)$ 拼在一起，做两次就好了。

这样，我们成功在 $O(T\log n)$ 的时间复杂度解决了该问题。

## 2

代码很丑。

```cpp
#include<bits/stdc++.h>
constexpr int rSiz=1<<21;
char rBuf[rSiz],*p1=rBuf,*p2=rBuf;
#define gc() (p1==p2&&(p2=(p1=rBuf)+fread(rBuf,1,rSiz,stdin),p1==p2)?EOF:*p1++)
template<class T>void rd(T&x){
	char ch=gc();
	for(;ch<'0'||ch>'9';ch=gc());
	for(x=0;ch>='0'&&ch<='9';ch=gc())
		x=(x<<1)+(x<<3)+(ch^48);
}
#define ll long long
ll dfs(ll l,ll r,int d,ll k){
	if(k<l||k>r)return k;
	if(l+1==r)return k>l?l:r;
	for(--d;!((r-l+1)>>d&1);--d);
	if(r-l+1==(1ll<<d)){
		if(l&1)return (k&1)?k+1:k-1;
		else return (k&1)?k-1:k+1;
	}//打表发现此时每一对数都需要交换
	if(k<=r-(1ll<<d))return dfs(l,r-(1ll<<d),d,k);
	else if(k>=l+(1ll<<d))return dfs(l+(1ll<<d),r,d,k);
	else return k;
}
ll n,k;
void solve(){
	rd(n),rd(k);
	if(~n&1)printf("%lld\n",dfs(1,n,63,k));
	else printf("%lld\n",dfs(1,n-1,63,dfs(2,n,63,k)));
}
int main(){
	int T;rd(T);
	for(;T;T--)solve();
}
```

---

### 题解 3：AGC061A 题解

- 作者：Francais_Drake（UID 546086）
- 发布时间：2023-02-16 07:48
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/fuhmv1py

# [[AGC061A] Long Shuffle](https://www.luogu.com.cn/problem/AT_agc061_a)
考虑进行 `shuffle(1,2n)` 后，一定有且只有某些 $a_{2i-1},a_{2i}$ 互换。

证明：考虑将 `shuffle(1,2n)` 拆成 `shuffle(1,2n-2)`、`shuffle(2,2n-1)`、`shuffle(2,2n-1)`、`shuffle(3,2n)`。考虑归纳，设 `shuffle(1,2n-2)` 时只会对某些 $a_{2i-1},a_{2i}$ 互换，则中间两个 `shuffle(2,2n-1)` 可以抵消，而 `shuffle(1,2n-2)` 和 `shuffle(3,2n)` 均只会将某些 $a_{2i-1},a_{2i}$ 互换；且 `n=1` 时只会交换 $a_1,a_2$；所以该命题成立。

此时设 $P_{i,j}$ 为 `shuffle(1,2i)` 时 $a_{2j-1}$ 和 $a_{2j}$ 是否互换，则有 $P_{i,j}=P_{i-1,j}\oplus P_{i-1,j-1}$（非法 $P$ 值可以设为 $0$），初值有 $P_{1,1}=1$。此时可以发现递推方式类似组合数（其实 $P_{i,j}$ 就是 $\binom{i-1}{j-1}\bmod 2$ 的值），就很好处理了。然后 $n$ 为奇数时可以拆成 `shuffle(1,n-1)` 和 `shuffle(2,n)` 也很好处理。
### 代码
```cpp
#include <bits/stdc++.h>
using namespace std;
#define ll long long
int t; ll n,k,a;
inline bool P(ll i,ll j){
	ll si=0,sj=0,k=i-j;
	while(i>>=1) si+=i;
	while(j>>=1) sj+=j;
	while(k>>=1) sj+=k;
	return si==sj;
}
inline ll S(ll i,ll j){
	return ((j-1)^P((i-1)>>1,(j-1)>>1))+1;
}
int main(){
	scanf("%d",&t);
	while(t--){
		scanf("%lld%lld",&n,&k);
		if(n&1){
			if(k!=n) a=S(n-1,k);
			if(k!=1&&S(n-1,k-1)!=k-1){
				if((k^=1)!=n) a=S(n-1,k);
				else a=n;
			}
		}
		else a=S(n,k); printf("%lld\n",a);
	}
	return 0;
}
```

---

### 题解 4：题解：AT_agc061_a [AGC061A] Long Shuffle

- 作者：lbh123（UID 1405239）
- 发布时间：2026-07-27 10:43
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/wetxyhhs

### 题意：

给定一个数组 $a$，$a_i=i$。

有一个函数 $shuffle(l,r)$ 下文简称 $s(l,r)$ ，它的定义是：

* 当 $l+1=r$ 时交换 $a_l$ 和 $a_r$ 然后结束操作。
* 否则先执行 $s(l,r+1)$ 再执行 $s(l+1,r)$

一共 $T$ 组询问每组询问给两个数 $n$ 和 $k$，分别代表数组 $a$ 的长度和要输出的 $a_k$。

我们进行一次 $s(1,n)$，输出 $a_k$ 的值。

### 做法：

经过简单打表手玩后发现：长度为偶数的序列经过操作后每个位置的元素要么与相邻的元素交换，要么不动。

同时我们发现这个操作对于一个长度是偶数的区间是可逆的，就是操作偶数次等于没操作。

那么我们先假设 $n$ 是偶数，把式子进行一个推导：
$$
s(l,r)\\
=s(l,r-1),s(l+1,r)\\
=s(l,r-2),s(l+1,r-1),s(l+1,r-1),s(l+2,r)
$$
我们发现中间进行了两次 $s(l+1,r-1)$，就相当于没操作，所以：
$$
=s(l,r-2),s(l+2,r)\\
=s(l,r-3),s(l+1,r-2),s(l+2,r-1),s(l+3,r)\\
=\color{black}s(l,r-4),\color{red}s(l+1,r-3)\color{black},\color{red}s(l+1,r-3)\color{black},\color{blue}s(l+2,r-2)\color{black},\color{blue}s(l+2,r-2)\color{black},\color{yellow}s(l+3,r-1)\color{black},\color{yellow}s(l+3,r-1)\color{black},s(l+4,r)\\
$$
然后我们~~氢松的~~发现中间的都能够消掉，于是：
$$
=s(l,r-2^t),s(l+2^t,r)
$$
所以偶数长度的区间可以拆成两个不重叠的子区间。

我们还发现区间长度为 $2$ 的幂次时区间内所有数都两两交换。

我们设 $T=2^t$，那么对于单点查询 $k$，我们只需要判断：

* 当区间长度为 $2$ 的幂次时区间内所有数都两两交换。

否则：

* $k\in[l,r-T]$ 时，递归左边的 $s(l,r-T)$。
* $k\in[l+T,r]$ 时，递归右面的 $s(l+T,r)$。
* $k$ 在中间即 $k\in(r-T,l+T)$ 时，直接返回 $k$。

那奇数长度的区间就可以拆成两个偶数长度区间 $s(l,r-1),s(l+1,r)$，分别做一遍就行了。

### 代码：

```cpp
//#pragma GCC optimize("O2")
#include<bits/stdc++.h>
using namespace std;
#define int long long
int T,n,k;
int shuffle(int l,int r,int t,int k){
	if(k<l||k>r){
		return k;
	}
	if(l+1==r){
		if(k>l){
			return l;
		}
		return r;
	}
	t--;
	while(((r-l+1)>>t&1)==0){
		t--;
	}
	int s=1ll<<t;
	if(r-l+1==s){
		if(l%2==1){
			if(k%2==1){
				return k+1;
			}
			return k-1;
		}else{
			if(k%2==1){
				return k-1;
			}
			return k+1;
		}
	}
	if(k<=r-s){
		return shuffle(l,r-s,t,k);
	}else if(k>=l+s){
		return shuffle(l+s,r,t,k);
	}else{
		return k;
	}
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>T;
	while(T--){
		cin>>n>>k;
		if(n%2==0){
			cout<<shuffle(1,n,63,k)<<"\n";
		}else{
			cout<<shuffle(1,n-1,63,shuffle(2,n,63,k))<<"\n";
		}
	}
	return 0;
}
```

---

### 题解 5：[AGC061A] Long Shuffle 题解

- 作者：User_Unauthorized（UID 746760）
- 发布时间：2023-10-26 21:32
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qw8bsy0d

## 题意

给定一个满足 $A_i=i$ 的排列 $A$，求对其进行一次 $\mathrm{shuffle}(1,N)$ 操作后其第 $K$ 项的值。其中 $\mathrm{shuffle}(L,R)$ 的定义如下：
- 若 $R = L + 1$，那么交换 $A_L$ 和 $A_R$ 的值
- 否则，依次执行 $\mathrm{shuffle}(L,R-1)$, $\mathrm{shuffle}(L+1,R)$

（$1 \le T \le 1000, 1 \le K \le N \le 10^{18}$）。

## 题解

[$\tt{cnblogs}$](https://www.cnblogs.com/User-Unauthorized/p/solution-AGC061A.html)

通过计算出 $N$ 较小时的情况我们可以发现若 $N$ 为偶数，对于一对下标，在执行操作 $\mathrm{shuffle}(1,n)$ 操作后，有 $2i - 1, 2i$，有 $A_{2i - 1} = 2i - 1, A_{2i} = 2i$ 或 $A_{2i - 1} = 2i, A_{2i} = 2i - 1$ 成立。换句话说，就是在 $N$ 为偶数时，只会交换一些相邻且互不相交的数对。

考虑使用归纳法证明，设 $N = 2K$，当 $K = 1$ 时命题成立，对于 $K > 1$ 的情况，可以发现会依次执行如下操作：

- $\mathrm{shuffle}(1,2K-2)$
- $\mathrm{shuffle}(2,2K-1)$
- $\mathrm{shuffle}(2,2K-1)$
- $\mathrm{shuffle}(3,2K)$

可以发现中间两次 $\mathrm{shuffle}(2,2K-1)$ 操作相互抵消，所以只会剩下两个操作区间长度为 $N - 2$ 的子操作，故命题成立。

因此在 $N = 2K$ 的情况下，只要计算出数对 $2i - 1, 2i$ 被操作的次数即可计算出对应位置的值。可以发现在初始时区间长度为 $2K$，至最后会缩减至 $2$，每次缩减有两种方案：右移左边界和左移右边界，那么从 $N = 2K$ 缩减至数对 $2i - 1, 2i$ 共需要缩减 $K - 1$ 次，只有恰好缩减 $i - 1$ 次右边界才能使得最终操作的数对为 $2i - 1, 2i$，可以计算出方案数为 $\dbinom{K - 1}{i - 1}$。由于交换只有两种状态，那么我们只需要计算出 $\dbinom{K - 1}{i - 1} \bmod 2$ 即可。使用卢卡斯定理直接计算即可在 $\mathcal{O}(\log N)$ 的时间内完成计算。但是存在如下结论：

$$\dbinom{n}{m} \equiv 1 \bmod 2 \Leftrightarrow n \operatorname{AND} m = m$$

其中 $\operatorname{AND}$ 表示按位与操作。

证明可以考虑卢卡斯定理的过程，设二进制下 $n$ 的每一位依次为 $a_i$，$m$ 的每一位依次为 $b_i$，那么有

$$\dbinom{n}{m}\bmod 2 = \prod\limits_{i}\dbinom{a_i}{b_i}$$

那么 $\dbinom{n}{m} \equiv 1 \bmod 2$ 的充要条件即为 $\forall i, \dbinom{a_i}{b_i} = 1$，即 $a_i \operatorname{AND} b_i = b_i$，即 $n \operatorname{AND} m = m$。

因此我们可以快速计算 $\dbinom{K - 1}{i - 1} \bmod 2$ 的值，若 $N$ 为奇数那么分别计算两次区间长度为偶数的情况即可。

## Code

```cpp
#include <bits/stdc++.h>

typedef long long valueType;

valueType query(valueType N, valueType K) {
    if (((N / 2 - 1) & ((K + 1) / 2 - 1)) == ((K + 1) / 2 - 1))
        return (K & 1) ? K + 1 : K - 1;
    else
        return K;
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    std::cout.tie(nullptr);

    valueType T;

    std::cin >> T;

    for (int testcase = 0; testcase < T; ++testcase) {
        valueType N, K;

        std::cin >> N >> K;

        if (N & 1)
            std::cout << query(N - 1, query(N - 1, K - 1) + 1) << std::endl;
        else
            std::cout << query(N, K) << std::endl;
    }

    return 0;
}
```

---

### 题解 6：题解：AT_agc061_a [AGC061A] Long Shuffle

- 作者：skyskyCCC（UID 541739）
- 发布时间：2024-03-30 19:40
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/nvirmtlc

## 前言。
啊，这就是 AGC 的第一题吗。~~不愧是我做不了的题目。~~

题目很清晰，不多赘述。刚开这道题的时候，感觉和之前做到的序列的翻转和异或有一定的相似之处。很有意思的一道题，比较考查数学分析归纳能力和总结性结论分析，同时还需要一点点的分类讨论的思想。
## 分析。
没有什么思路先考虑暴力：
```
#include<iostream>
#include<algorithm>
#include<cmath>
using namespace std;
int a[1005];
void work(int l,int r){
	if(l+1==r){
		swap(a[l],a[r]);
	}
	else{
		work(l,r-1);
		work(l+1,r);
	}
}
int main(){
	int t,n,k;
	cin>>t;
	for (int i=1;i<=t;i++){
		for (int i=1;i<=1005;i++){
		    a[i]=i;
	    }
		cin>>n>>k;
		work(1,n);
		cout<<a[k]<<"\n";
	}
	return 0;
}
```
坚持不懈地进行计算后整理得到一张表（仅展示前面的一部分）：
```
2 1
2 3 1
2 1 4 3
2 4 1 5 3
2 1 3 4 6 5 A
2 3 1 4 6 7 5 A
2 1 4 3 6 5 8 7
2 4 1 6 3 8 5 9 7
2 1 3 4 5 6 7 8 10 9 B
2 3 1 4 5 6 7 8 10 11 9 B
2 1 4 3 5 6 7 8 10 9 12 11 B
2 4 1 5 3 6 7 8 10 12 9 13 11 B
2 1 3 4 6 5 7 8 10 9 11 12 14 13 B
2 3 1 4 6 7 6 8 10 11 9 12 14 15 13 B
2 1 4 3 6 5 8 7 10 9 12 11 14 13 16 15 
```
考虑分析奇偶性。我们可以发现，当 $n$ 比较小且为偶数时，必定会在 $a_{2\times i-1}$ 和 $a_{2\times i}$ 两个数之间上交换。此时在偶数行中，要么是相邻的互换，要么不变。此时我们发现已经无法进展下去了，注意到表里后面有字母的的数字行，其中貌似有一些规律，比如在 $A$ 组中，我们观察到第一行出现了 $3$ 和 $4$ 同时第二行有 $4$。而 $B$ 组则更为明显，第一行存在 ```3 4 5 6 7 8``` 然后下一行存在 ```4 5 6 7 8``` 以此类推。其实如果我们数据多了，我们发现这个现象是很普遍的，并且形式上相近与三角形。

那么我们考虑换个思路，不妨用归纳法和找规律解决。接下来题目中的操作均用 $S\left(i,j\right)$ 来代替。

设 $n$ 为偶数，那么操作 $S\left(1,n\right)$ 相当于连续操作 $S\left(1,n-2\right)$ 和 $S\left(3,n\right)$。接下来的操作就比较难想了。我们考虑对在偶数行中的变的位置和不变的位置进行操作，我们之间将其变为二进制的形式。这样做的理由是：如果 $a_{2\times i-1}$ 和 $a_{2\times i}$ 进行操作，交换后就是 $1$ 所以可以将 $n$ 次操作后的位置上的数的结果看做是一个二进制数。我们设这个二进制数为 $M$ 则这两个操作就等价于在每一个位置上异或。根据异或的学习，我们不难发现（其中的 $zy$ 表示左移操作）：
$$M^\prime=M\oplus\left(M \ zy  \ 1\right)$$
然后之间把左移的操作放在每一个异或里面去，由于异或的分配律，然后展开式子，观察前面的系数，我们整理到一起可以发现这个正好是杨辉三角形的样子。近一步归纳我们可以得到：
- 当 $a_{2\times i-1}$ 和 $a_{2\times i}$ 的位置交换时，必定存在 $\binom{\frac{n}{2}-1}{i-1}$ 为奇数。

此时我们就分析完了偶数行的情况。奇数行同理，我们可以看成 $S\left(1,n-1\right)$ 和 $S\left(2,n\right)$ 的两次操作，同样分析我们将其转化为上一个偶数行的情况，分类讨论即可。

代码如下，仅供参考：
```
#include<iostream>
#include<algorithm>
#include<cmath>
#include<cstdio>
#include<cstring>
using namespace std;
long long t,n,k;
template <typename T> void read(T &x){
	x = 0;
	bool f = 0;
	char c = getchar();
	while (c < '0' || c > '9') f |= c == '-', c = getchar();
	while (c >= '0' && c <= '9') x = (x << 3) + (x << 1) + (c ^ 48), c = getchar();
	if (f) x = -x;
}
template <typename T> void write(T x){
	if (x < 0) putchar('-'), x = -x;
	if (x < 10) putchar(x + '0');
	else write(x / 10), putchar(x % 10 + '0');
}
//bool cheak(int l,int r){
//	if(((l/2-1)&(r/2))==r/2){
//		return true;
//	}
//	return false;
//}
int main(){
	read(t);
	while(t--){
		cin>>n>>k;
		k--;
		//开始分类讨论。 
		if(n%2==0){
			if(((n/2-1)&(k/2))==k/2){
			    k^=1;
			}
			write(k+1);
			printf("\n");
		}
		else{
			if(k){
				k--;
				if(((n/2-1)&(k/2))==k/2){
				    k^=1;
				}
				//不要忘了在操作后加回去。 
				k++;	
			}
			if(((n/2-1)&(k/2))==k/2){
				k^=1;
			}
			write(k+1);
			printf("\n");
		}
	}
	return 0;
}
```
## 后记。
讨论区里提到了许多高水平选手只用了半小时，那么像我这样前前后后用了将近两个个半小时的菜鸡是不是没有救了。

大家如有疑问，可以在评论区提出，我会尽力解答的。

---

### 题解 7：题解 [ARC061A] Long Shuffle

- 作者：Leasier（UID 201007）
- 发布时间：2023-02-13 08:58
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ogxnot8v

~~快乐打表找规律题。~~

打表可以发现：

- $n$ 为偶数时 $|a_k - k| \leq 1$。
- $n$ 为奇数时 $|a_k - k| \leq 2$。

而 $n$ 为奇数时我们只需要将其拆分为两个偶数的情况，下面讨论 $n$ 为偶数的情况。

对 `shuffle` 执行过程中相邻项交换的情况进行分析：

- 现在执行 `shuffle(l, l + 2k - 1)`。
- 第一步 `shuffle(l, l + 2k - 2)`，即先 `shuffle(l, l + 2k - 3)`、再 `shuffle(l + 1, l + 2k - 2)`。
- 第二步 `shuffle(l + 1, l + 2k - 1)`，即先 `shuffle(l + 1, l + 2k - 2)`、再 `shuffle(l + 2, l + 2k - 1)`。

注意到中间有两步是一模一样的。经归纳，我们发现可以这两步可以**抵消**，且实际**可能**有效的交换操作都发生在某些 $l + 2i - 2, l + 2i - 1$ 之间，且交换次数为 $C_{k - 1}^{i - 1}$。

于是我们判断这个组合数的奇偶性即可。奇偶性的判断可以判断子集关系。

代码：
```cpp
#include <iostream>

using namespace std;

typedef long long ll;

int a[7];

int main(){
	int t;
	cin >> t;
	for (int i = 1; i <= t; i++){
		ll n, k;
		cin >> n >> k;
		if (n % 2 == 0){
			ll x = (k - 1) / 2;
			if (((n / 2 - 1) & x) != x){
				cout << k << endl;
			} else if (k % 2 == 0){
				cout << k - 1 << endl;
			} else {
				cout << k + 1 << endl;
			}
		} else if (k == 1){
			cout << 2 << endl;
		} else if (k == n){
			cout << n - 2 << endl;
		} else {
			ll x = (n - 1) / 2 - 1;
			a[1] = -2;
			a[2] = -1;
			a[3] = 0;
			a[4] = 1;
			a[5] = 2;
			if (k % 2 == 0){
				ll y = k / 2 - 1, z = y + 1;
				if ((x & y) == y) swap(a[2], a[3]);
				if ((x & z) == z) swap(a[4], a[5]);
				if ((x & y) == y) swap(a[3], a[4]);
			} else {
				ll y = (k - 1) / 2, z = y - 1;
				if ((x & z) == z) swap(a[1], a[2]);
				if ((x & y) == y) swap(a[3], a[4]);
				if ((x & z) == z) swap(a[2], a[3]);
			}
			cout << k + a[3] << endl;
		}
	}
	return 0;
}
```

---

