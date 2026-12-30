# AT_arc205_e [ARC205E] Subset Product Problem

- 难度：省选/NOI−（difficulty=6）
- 标签：随机化, 快速沃尔什变换 FWT, 根号分治, 折半搜索 meet in the middle
- 提供者：洛谷
- 时间限制：6000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc205_e

## 题目描述

给定一个长度为 $n$ 的非负整数序列 $a_1,a_2,\dots,a_n$。对于所有 $1\le k\le n$，求解下面的问题：

- 对于所有 $1\le i\le k$，求出满足 $a_i\lor a_k=a_k$ 的所有 $a_i$ 的乘积。这里 $\lor$ 代表按位或运算。由于答案可能很大，只需要输出答案对 $998244353$ 取模的值。

## 输入格式

第一行输入 $n$（$1\le n\le4\times10^5$）。

第二行输入 $n$ 个非负整数 $a_1,a_2,\dots,a_n$（$0\le a_i<2^{20}$）。

## 输出格式

$n$ 行，第 $i$ 行的数表示 $k=i$ 时的答案对 $998244353$ 取模的值。

## 样例

### 样例输入 #1

```text
4
1 2 3 5
```

### 样例输出 #1

```text
1
2
6
5
```

### 样例输入 #2

```text
9
3 1 4 1 5 9 2 6 5
```

### 样例输出 #2

```text
3
1
4
1
20
9
2
48
100
```

### 样例输入 #3

```text
12
437926 528156 284664 1038330 692060 720863 602077 1027766 868190 532252 982711 876446
```

### 样例输出 #3

```text
437926
528156
284664
94842632
158208162
985930968
548875758
875494466
345599613
605424119
111381243
768586512
```

## 提示

对样例 $1$ 的说明：

- 当 $k=1$：对于 $i=1$ 来说，$a_i$ 和 $a_k$ 的位运算 $\mathrm{or}$ 是 $1$。因此，情况 $k=1$ 的答案是 $a_1=1$。
- 当 $k=2$：对于 $i=1,2$，$a_i$ 和 $a_k$ 的位运算 $\mathrm{or}$ 分别是 $3,2$。因此，情况 $k=2$ 的答案是 $a_2=2$。
- 当 $k=3$：对于 $i=1,2,3$，$a_i$ 和 $a_k$ 的位运算 $\mathrm{or}$ 都是 $3$。因此，情况 $k=3$ 的答案是 $a_1\times a_2\times a_3=6$。
- 当 $k=4$：对于 $i=1,2,3,4$，$a_i$ 和 $a_k$ 的位运算 $\mathrm{or}$ 分别是 $5,7,7,5$。因此，$k=4$ 的答案是 $a_1\times a_4=5$。

## 题解（共 17 篇，已抓取 17 篇）

### 题解 1：AT_arc205_e

- 作者：xujindong_（UID 603135）
- 发布时间：2025-09-09 17:06
- 点赞：14
- 原文链接：https://www.luogu.com.cn/article/1uyz0hn2

动态 FMT 问题有复杂度更优的随机化做法，来源是 [[集训队互测 2024] 观虫我](https://qoj.ac/problem/9518)，复杂度 $O(n(\frac43)^{\log V})$。

首先我们可以想到高低位分块的根号做法。考虑这个做法的实质是什么。现在对于每一位，有两种贡献的路径：修改时 $0\to 0,1\to 1$，查询时 $0\to 0/1,1\to 1$；修改时 $0\to 0/1,1\to 1$，查询时 $0\to 0,1\to 1$。要求最后修改对查询的贡献路径是 $0\to 0/1,1\to 1$。我们发现还存在第三种做法：修改时 $0\to 0,1\to 0/1$，查询时 $0\to 0/1,1\overset{-1}{\to}0$。其实际意义是维护 $g_S=\prod_{S\subseteq T}f_T$，则 $f_S=\prod_{S\subseteq T}g_T^{(-1)^{|T|-|S|}},\prod_{T\subseteq S}f_T=\prod_{T\in S}\prod_{S\subseteq A}g_A^{(-1)^{|A|-|T|}}=\prod_{A\subseteq U}g_A^{\sum_{T\subseteq A\cap S}(-1)^{|A|-|T|}}=\prod_{T\subseteq U}g_T^{(-1)^{|T|}[T\cap S=\varnothing]}$。这相当于把 $\begin{bmatrix}1&1\\0&1\end{bmatrix}$ 分解为两个矩阵的乘积，有 $\begin{bmatrix}1&1\\0&1\end{bmatrix}=\begin{bmatrix}1&0\\0&1\end{bmatrix}\begin{bmatrix}1&1\\0&1\end{bmatrix}=\begin{bmatrix}1&1\\0&1\end{bmatrix}\begin{bmatrix}1&0\\0&1\end{bmatrix}=\begin{bmatrix}1&0\\1&1\end{bmatrix}\begin{bmatrix}1&1\\-1&0\end{bmatrix}$。

现在有三种做法，可以证明，对每一位随机取一种规则，最后的期望复杂度是 $O(n(\frac43)^{\log V})$，这是因为每次操作每一位有 $\frac 13$ 的概率被枚举两次，则每一位平均被枚举 $\frac 43$ 次。还有一个问题是这样不太稳定，只要有一次随出较多的位被枚举两次就寄了。因此离线下来，随机 $20$ 种规则，取开销最小的即可。这个题是乘法，查询时把除掉的乘在一起，求一次逆元。

```cpp
#include<bits/stdc++.h>
using namespace std;
char buf1[2097152],*ip1=buf1,*ip2=buf1;
inline int getc(){
  return ip1==ip2&&(ip2=(ip1=buf1)+fread(buf1,1,2097152,stdin),ip1==ip2)?EOF:*ip1++;
}
template<typename T>void in(T&a){
  T ans=0;
  char c=getc();
  for(;c<'0'||c>'9';c=getc());
  for(;c>='0'&&c<='9';c=getc())ans=ans*10+c-'0';
  a=ans;
}
template<typename T,typename ...Args>void in(T&a,Args&...args){
  in(a),in(args...);
}
const int mod=998244353;
int n,x[400005],a,b,c,f[1048576];
long long minn=0x3f3f3f3f3f3f3f3f;
template<typename T>T qpow(T a,T b,T n,T ans=1){
  for(a%=n;b;b>>=1)b&1&&(ans=1ll*ans*a%n),a=1ll*a*a%n;
  return ans;
}
template<typename T>T inv(T a,T b){
  return qpow(a,b-2,b);
}
int main(){
  srand(time(0));
  for(int i=0;i<1<<20;i++)f[i]=1;
  in(n);
  for(int i=1;i<=n;i++)in(x[i]);
  for(int j=1;j<=20;j++){
    int maska=0,maskb=0,maskc=0;
    long long sum=0;
    for(int i=0;i<20;i++){
      int temp=rand()%3;
      if(temp==0)maska|=1<<i;
      else if(temp==1)maskb|=1<<i;
      else maskc|=1<<i;
    }
    for(int i=1;i<=n;i++){
      sum+=1<<__builtin_popcount((~x[i]&maskb)|(x[i]&maskc));
      sum+=1<<__builtin_popcount((x[i]&maska)|(~x[i]&maskc));
    }
    if(sum<minn)minn=sum,a=maska,b=maskb,c=maskc;
  }
  for(int i=1;i<=n;i++){
    int mask1=(x[i]&a)|(x[i]&b),mask2=(~x[i]&b)|(x[i]&c),u=1,d=1;
    for(int j=mask2;;j=(j-1)&mask2){
      f[j|mask1]=1ll*f[j|mask1]*x[i]%mod;
      if(!j)break;
    }
    mask1=x[i]&b,mask2=(x[i]&a)|(~x[i]&c);
    for(int j=mask2;;j=(j-1)&mask2){
      if(__builtin_parity(j&c))d=1ll*d*f[j|mask1]%mod;
      else u=1ll*u*f[j|mask1]%mod;
      if(!j)break;
    }
    cout<<1ll*u*inv(d,mod)%mod<<'\n';
  }
  return 0;
}
```

---

### 题解 2：题解：AT_arc205_e [ARC205E] Subset Product Problem

- 作者：amaimaic（UID 763542）
- 发布时间：2025-09-08 16:31
- 点赞：12
- 原文链接：https://www.luogu.com.cn/article/yo5vg98o

一道神秘 trick 题。

发现直接枚举当前点并枚举子集是 $O(n\max a_i)$ 的，需要优化。

还有一个暴力的做法是枚举当前点的所有超集并更新答案，这个做法也是 $O(n\max a_i)$ 的。

不妨尝试均摊这个东西。

考虑把一个 $a_i$ 拆分成 $p$，$q$ 两个数字表示，对于每一个 $a_i \le 2^{20}$，可以表示为 $p$，$q \le 2^{10}$。

不妨记 $f_{i, j}$ 表示所有 $q = j$ 且 $p$ 是 $i$ 的子集的所有值的积。 

每次加入一个 $p$，$q$ 可以直接枚举 $p$ 的超集 $S$ 并更新 $f_{S,q}$。

然后查询 $p$，$q$ 答案的时候，我们枚举 $p$ 的子集 $T$，并将 $f_{p,T}$ 计算入答案中。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long

const int N = 3e6 + 10;
const int mod = 998244353;

int n, a[N], d[N];

int mul (int a, int b) {return a * b % mod;}

void solve() {
    cin >> n;
    for (int i = 1 ; i <= n ; i ++) cin >> a[i];
    for (int i = 0 ; i < (1 << 20) ; i ++) d[i] = 1;
    for (int i = 1 ; i <= n ; i ++) {
        int p = a[i] >> 10, q = a[i] & ((1 << 10) - 1), ans = 1;
        for (int s = p ; s < (1 << 10) ; s = (s + 1) | p) d[(s << 10) | q] = mul (d[(s << 10) | q], a[i]);
        for (int s = q ;  ; s = (s - 1) & q) { 
            ans = mul(ans, d[(p << 10) | s]);
            if (s == 0) break;
        }
        cout << ans << '\n';
    }
}
signed main() {
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);

    int t = 1;
    // cin >> t;
    while (t--) solve();
}
```

---

### 题解 3：题解：AT_arc205_e [ARC205E] Subset Product Problem

- 作者：_Acheron_（UID 984018）
- 发布时间：2025-09-09 16:11
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/7exdxfr2

搞笑不用脑子的卡常解法。

考虑维护 $f_s$ 表示当前所有 $s$ 子集的乘积。使用高维前缀和可以做到单次 $O(V\log V)$。然而 $O(nV\log V)$ 的复杂度还是太爆炸了。

直接根号重构，每 $\sqrt{V\log V}$ 次就重构一次 $f$，新加入的数直接暴力算即可。就可以做到 $O(n\sqrt{V\log V})$，然后相信 AT 神机就好了。

---

### 题解 4：题解：AT_arc205_e [ARC205E] Subset Product Problem

- 作者：_xixi（UID 1126318）
- 发布时间：2025-09-08 18:18
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/k4mljqoh

### [AT_arc205_e [ARC205E] Subset Product Problem](https://www.luogu.com.cn/problem/AT_arc205_e)

如果没有 $i\le k$ 的限制就是 FWT 板子。发现如果你对于当前 $a_k$ 暴力枚举子集或对于 $a_i$ 暴力枚举超集都是不行的，但是发现可以平衡一下。具体的，设 $sum_{x,y}$ 表示前 $10$ 位是 $x$，后 $10$ 位是 $y$ 的子集。每次更新或询问都是 $O(2^{10})$ 的。

```cpp
#include <bits/stdc++.h>
#define ll long long
#define fi first
#define se second
#define pb push_back
#define pii pair<int, int>
using namespace std;

const int maxn = 5e6 + 5;
const int maxm = 2049;
const int mod = 998244353;
int n, a[maxn], B = (1 << 10) - 1, sum[maxm][maxm];

void insert(int x){
    int y = x & B, w = x;
    x >>= 10;
    for(int s = B ^ y; ; s = (s - 1) & (B ^ y)){
        sum[x][B ^ s] = 1ll * sum[x][B ^ s] * w % mod;
        if(!s) break;
    }
}

int query(int x){
    int y = x & B, ans = 1;
    x >>= 10;
    for(int s = x; ; s = (s - 1) & x){
        ans = 1ll * ans * sum[s][y] % mod;
        if(!s) break;
    }
    return ans;
}

signed main(){
    ios::sync_with_stdio(false);
    cin.tie(0);
    cout.tie(0);

    for(int i = 0; i < 1 << 10; i++) for(int j = 0; j < 1 << 10; j++) sum[j][i] = 1;
    cin >> n;
    for(int i = 1; i <= n; i++){
        cin >> a[i];
        insert(a[i]);
        cout << query(a[i]) << '\n';
    }

    return 0;
}

```

---

### 题解 5：题解：AT_arc205_e [ARC205E] Subset Product Problem

- 作者：zzy0618（UID 815796）
- 发布时间：2025-09-08 19:57
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/nlr0qh2j

好的，又卡了 INF 年。


直接看感觉不弱于子集卷积，但这个 6s 的时限不免让人去想一些力大砖飞的做法。

看上去只有 $O(n\sqrt V)$ 的能凑到 $4\times 10^8$ 级别的复杂度。

然后我们有两种直接的做法：

- 维护一个桶，然后对于每个数暴力查。修改 $O(1)$，查询 $O(V)$

- 维护一个“前缀”和，也就是考虑当前数对于每个 $x$ 是否有贡献。修改 $O(V)$，查询 $O(1)$。

然后就是根号分治，对于二进制下前 $10$ 位用第一种方法，后 $10$ 位用第二种方法。

修改时相当于前一半直接入桶，后一半做考虑贡献。查询时相当于后一半直接能查询，前一半遍历桶。

复杂度就是 $O(n\sqrt V)$。

```cpp
#include<bits/stdc++.h>
#define F(i,a,b) for(int i=(a);i<=(b);++i)
using namespace std;
const int N=1048576,M=1023,P=998244353;
int n,b[N];
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0),cout.tie(0);
    cin>>n;
    F(i,0,N-1)b[i]=1;
    while(n--){
        int x,r=1;cin>>x;
        int f=x>>10,g=x&M;
        F(i,0,M)
            if((g|i)==i)
                b[f<<10|i]=1ll*x*b[f<<10|i]%P;
        F(i,0,M)
            if((f|i)==f)
                r=1ll*r*b[i<<10|g]%P;
        cout<<r<<'\n';
    }return 0;
}
```

---

### 题解 6：题解：AT_arc205_e [ARC205E] Subset Product Problem

- 作者：yangmingshuo114514（UID 775213）
- 发布时间：2025-09-08 19:53
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/irfjyjdr

给出一种不同于官解的方法。

### 简要题意

对于所有 $1\le i\le n$，求出满足 $j\le i,(a_j|a_i)=a_i$ 的 $a_j$ 的积。

### 思路

法 1：直接暴力枚举，可以做到 $O(n^2)$。但这个东西是远远过不了的。

法 2：如果不考虑 $j\le i$ 的这个限制，直接 `FWT` 或者 `FMT` 就可以在 $O(\max a\log(\max a))$ 对于在值域中的所有 $i$ 求出 $\prod\limits_{(a_j|i)=i}a_j$。位置 $i$ 上的答案 $ans_i$ 就等于 $\prod\limits_{(a_j|a_i)=a_i} a_j$。

这题需要考虑 $j\le i$ 的限制，消除这个限制一个方法是 `cdq` 分治。

首先设位置 $i$ 上答案 $ans_i$ 的初始值为 $a_i$。这样 $j\le i$ 的条件就会变成 $j<i$。

当我们要计算区间 $[l,mid]$ 对 $[mid+1,r]$ 的贡献时：

* 若 $l=r$，直接返回。

* 若 $l\ne r$，先递归计算 $[l,mid]$ 和 $[mid+1,r]$ 内部产生的贡献，然后用 `FWT` 或 `FMT` 算出所有 $i$ 的 $\prod\limits_{j\in[l,mid],(a_j|i)=i}a_j$，然后就可以直接得出对右边的贡献了。

一共有 $O(n)$ 个区间，每个区间一次 `FWT` 的时间复杂度是 $O(\max a\log(\max a))$。总时间复杂度 $O(n\max a\log(\max a))$。

这个东西似乎比暴力还劣啊，别着急，这个方法对法 3 有参考价值。

法 3：继续是 `cdq` 分治。但我们能否在求解一个区间的答案时把两种方法结合在一起？

暴力枚举法的时间复杂度只基于区间长度，而 `FWT` 或 `FMT` 的方法的时间复杂度只基于值域。在区间长度较大时，用后者的时间复杂度更优；在区间长度较小时，用前者的时间复杂度更优。所以我们用类似一种根号分治的方法进行分治处理。

因为此题较为卡常，所以我们需要考虑常数因子，下面只考虑进行乘积的次数。

设区间长度为 $n$，暴力枚举法的时间复杂度即为 $O(\frac{n^2}{4})$，而 `FWT` 或 `FMT` 的方法的时间复杂度恒定为 $O(\frac{\max a\log(\max a)}{2})$（还有初始化和统计答案时的 $O(n)$ 忽略不计）。

假设前 $x$ 层用 `FWT` 或 `FMT`，这一部分的时间复杂度为 $O(2^x\times\frac{\max a\log(\max a)}{2})=O(2^{x-1}\times\max a\log(\max a))$。然后后面层的时间复杂度为 $O(2^x\times(\frac{n}{2^{x+1}})^2+2^{x+1}\times(\frac{n}{2^{x+2}})^2+2^{x+2}\times(\frac{n}{2^{x+3}})^2+\cdots)=O(\frac{n^2}{2^{x+2}}+\frac{n^2}{2^{x+3}}+\frac{n^2}{2^{x+4}}+\cdots)=O(\frac{n^2}{2^{x+1}})$。

二者的和最小取 $O(2\sqrt{2^{x-1}\times\max a\log(\max a)\times\frac{n^2}{2^{x+1}}})=O(\sqrt{\max a\log(\max a)\times{n^2}})$。取极限情况，$\max a=2^{20},n^2=(4\times 10^5)^2=1.6\times 10^{11}$。计算一下时间复杂度应该是 $O(\sqrt{2^{20}\times 20\times 1.6\times10^{11}})\thickapprox1.8\times 10^9$，预测 6 秒应该可以过。取等条件是 $2^{x-1}\times\max a\log(\max a)=\frac{n^2}{2^{x+1}}$ 即 $2^x=\frac{n^2}{\max a\log(\max a)}\thickapprox 87$。我们知道这个 $x$ 肯定无法取整数，所以我们取与 $87$ 较为接近的 $2$ 的幂 $2^x=64$ 即可。

### 代码
（虽然不及官解简洁，但容易想到，还是一种好方法的）：

```cpp
#include<bits/stdc++.h>
#define il inline
#define re register
using namespace std;
const int mod=998244353;
const int siz=400000;
const int mx=(1<<20);
int n,a[siz+5],lim,ans[siz+5],f[mx+5];
il void mul(int &x,int &y){x=1ll*x*y%mod;}
int ans1[mx*20+5],ans2[mx*20+5],tot;
il void fwt(){for(re int i=1;i<=tot;i++) mul(f[ans2[i]],f[ans1[i]]);}
void cdq(int l,int r){
	if(l==r) return;
	int mid=l+r>>1;
	cdq(l,mid);cdq(mid+1,r);//递归实现左右区间
	if((r-l+1)>lim){
		for(re int i=0;i<mx;i++) f[i]=1;
		for(re int i=l;i<=mid;i++) mul(f[a[i]],a[i]);
		fwt();
		for(re int i=mid+1;i<=r;i++) mul(ans[i],f[a[i]]);
	}//长区间fwt
	else for(re int i=l;i<=mid;i++)
		for(re int j=mid+1;j<=r;j++)
			if((a[i]|a[j])==a[j])
				mul(ans[j],a[i]);//短区间暴力
}
il void init(){
	for(int i=2;i<=mx;i<<=1)
		for(int j=0;j<mx;j+=i)
			for(int k=j;k<(j|(i>>1));k++){
				ans1[++tot]=k;
				ans2[tot]=(k|(i>>1));
			}
}//预处理k和k|(i>>1)减少三层循环的常数
int main(){
	init(); 
	scanf("%d",&n);
	for(int i=1;i<=n;i++){
		scanf("%d",&a[i]);
		ans[i]=a[i];//初始值设为a_i
	}
	lim=(n>>6);
	cdq(1,n);
	for(int i=1;i<=n;i++) printf("%d\n",ans[i]);
	return 0;
}
```

---

### 题解 7：AT_arc205_e [ARC205E] Subset Product Problem

- 作者：正负君（UID 389884）
- 发布时间：2026-10-18 19:22
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/t38sabaq

折半搜索、DP。

## 题意

给定一个长为 $n$ 的序列 $a$，对于每个 $k\in [1,n]$ 求 $\prod_{1\le i\le k,a_i\lor a_k=a_k} a_i$。

其中 $n\le 4\times 10^5$。

## 思路

用二进制表示即为 $ a_i\subseteq a_k$。发现 $\log \max a_i\le 20$，考虑把一个数拆成 $h,l$ 两部分，分别是其二进制下高 $10$ 位和低 $10$ 位。可以通过均摊让一个复杂度为 $O(2^V)$ 的状物变成 $O(2^{\frac V 2})$。

考虑按序列的顺序依次插入和查询。设 $f_{h,l}$ 表示高 $10$ 位为 $h$ 的**子集**，低 $10$ 位为 $l$ 的数的乘积。

对于插入操作来说，取其 $(h,l)$，则可以枚举 $h$ 的**超集** $h'$，则有转移 $f_{h,l}\to f_{h',l}$。可以做到 $O(2^{\frac{\log V}{2}})$。

对于查询操作来说，取其 $(h,l)$，则可以枚举 $l$ 的**子集** $l'$，则有 $ans\gets f_{h,l'}$，以为 $f_{h,l}$ 中的 $h$ 是包含其子集的，所以不会漏贡献。可以做到 $O(2^{\frac{\log V}{2}})$。

总共要做 $n$ 次，总时间复杂度为 $O(n\times 2^{\frac{\log V}{2}})$，其中 $V=2^{20}$。

实现上，可以优化一个特例：如果当前 $a_i=0$，那么之后的 $ans=0$。

::::success[代码]

```cpp line-numbers
#include<iostream>
#include<algorithm>
#define int long long
using namespace std;
const int N=4e5+10,mod=998244353,M=10;
int n,a[N],f[1<<M][1<<M];
signed main()
{
  ios::sync_with_stdio(false);
  cin.tie(nullptr);
  cin>>n;
  fill(f[0],f[0]+(1<<M)*(1<<M),1);
  bool flag=true;
  for(int i=1,h,l,ans; i<=n; ++i)
  {
    cin>>a[i];
    if(!a[i])flag=false;
    if(!flag)
    {
      cout<<"0\n";
      continue;
    }
    h=a[i]>>M;
    l=a[i]&((1<<M)-1);
    ans=1;
    for(int H=h; H<(1<<M); H=(H+1)|h)(f[H][l]*=a[i])%=mod;
    for(int L=l;; L=(L-1)&l)
    {
      (ans*=f[h][L])%=mod;
      if(!L)break;
    }
    cout<<ans<<'\n';
  }
  return 0;
}
```

::::

---

### 题解 8：[ARC205E] Subset Product Problem 題解

- 作者：DengDuck（UID 501947）
- 发布时间：2025-09-08 21:16
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/eb5dxa55

場上寫了根號重構發現沒過，感覺確實很垃圾所以就丟掉寫了正解，然後發現 $B=4000$ 就過了，哦哦，還有這種 Sol 的，給日本速度磕頭了。

注意到不帶插入就是一個 FWT 的板子，是簡單的，所以我們考慮根號重構——對於插入操作建立一個緩存區，緩存最新的一些操作，那麼我們暴力計算緩存區內元素的貢獻。

我們設置一個閾值 $B$，當緩存區內操作的數量達到 $B$ 的時候我們就清空緩存區，並且對於現有的所有元素跑一次 FWT，暴力重構。

那麼每次操作其實就是緩存區內的貢獻加上緩存區外的貢獻，前者我們已經知道了可以暴力計算，後者我們已經通過重構得到了數據，可以直接調取。

所以時間複雜度就是 $\mathcal O(\dfrac n B n \log n+nB)$，$B=4000$ 時可以通過。

```cpp
#include<bits/stdc++.h>
#define LL long long
using namespace std;
const int N=4e5+5,M=1<<20,Mod=998244353,B=4000;
LL F[M],A[N];
int n,TOT;
int main()
{
    ios::sync_with_stdio(0);
    cin.tie(0),cout.tie(0);
	cin>>n;
	for(int j=0;j<M;j++)F[j]=1;
	for(int i=1;i<=n;i++)
	{
		cin>>A[i];
		if(i%B==0)
		{
			for(int j=0;j<M;j++)F[j]=1;
			for(int j=1;j<=i;j++)F[A[j]]=F[A[j]]*A[j]%Mod;
			for(int j=0;j<20;j++)
			for(int i=0;i<M;i++)
			{
				if((i>>j)&1)F[i]=F[i]*F[i-(1<<j)]%Mod;
			}
		}
		LL Ans=1;
		int j=i;
		while(j%B&&j!=0)
		{
			if((A[j]|A[i])==A[i])Ans=Ans*A[j]%Mod;
			j--;
		}
		Ans=Ans*F[A[i]]%Mod;
		cout<<Ans<<endl;
	}
}
```

---

### 题解 9：题解 AT_arc205_e [ARC205E] Subset Product Problem

- 作者：JuRuoOIer（UID 476093）
- 发布时间：2025-09-08 17:46
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/a3l6j01o

# 题解 AT_arc205_e [ARC205E] Subset Product Problem

[其他题](https://www.luogu.com.cn/article/k1s82bv8)

区区 $2100$ 分小破题，也想防我？（其实是题太简单了）

这个题上来能够发现他求的其实就是前 $k$ 个数中 $a_k$ 在二进制下 $1$ 的子集。

然后考虑爆搜，发现这是个枚举子集，单次复杂度最坏是 $O(2^{\log V})$（其实就是 $V$）的。然后发现 $\log V$ 只有 $20$，可以 Meet in the Middle，然后做完了。

是的，我们做完了。复杂度是两半枚举子集的复杂度**相加**，所以单组最坏是 $O(2^{\frac{1}{2}\log V})$ 的，极限情况下 $4\times10^5\times1024\approx4\times10^8$，按 AT 机子的速度，6s 完全能过。

:::info[相似题目推荐]
<https://atcoder.jp/contests/abc300/tasks/abc300_g>
:::

---

### 题解 10：题解：AT_arc205_e [ARC205E] Subset Product Problem

- 作者：RainRecall（UID 761125）
- 发布时间：2025-09-08 17:28
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/wt5zem0l

提供一种很暴力的做法，考虑对 $A$ 进行分块，每 $B$ 个元素一块，那么对于一个元素，它的答案就是块内它之前的元素对它的贡献和之前所有块对它的贡献之和。

- 块内贡献：直接枚举之前块内的每个元素，如果满足就记录答案，单次 $O(B)$，总复杂度 $O(nB)$。

- 整块贡献：枚举之前的所有块，如果我们能预处理出来每个块内对于每个 $i$ 的子集积，那么我们就可以做到总复杂度 $O(\frac{n^2}B)$。实际上是可以预处理的，我们可以在 $O(V\log V)$ 的时间复杂度内对一块进行高维前缀和，从而总复杂度 $O(\frac{nV\log V}B)$。

那么总的时间复杂度是 $O(nB+\frac{nV\log V}B)$，取 $B=\sqrt{V\log V}$ 得到最优：$O(n\sqrt{V\log V})$。

只比正解多半个 $\log$，也是很容易通过的。

[Code Link](https://atcoder.jp/contests/arc205/submissions/69079723)，这是赛时提交。点开你就可以发现这份代码以 $5.999$ 秒的逆天时间通过了这题（不是）。

---

### 题解 11：题解：AT_arc205_e [ARC205E] Subset Product Problem

- 作者：Expert_Dream（UID 768530）
- 发布时间：2025-09-08 15:50
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xlkbr6wy

对于位运算通常都比较暴力，也找不到规律。

范围是 $2^{20}$ 可以考虑将这个数分开成两个 $2^{10}$ 级别的数合并。

形式上，用 $(p_i,q_i)$ 来表示 $a_i$，则有 $a_i = p_i \times 2^{10} + q_i$。

答案可以表示为 $ \prod_{\substack{1\le i\le k\\ a_i \lor a_k} }a_i$。

整理得 $\prod_{\substack{1\le i\le k} }a_i[p_i \lor p_k \land q_i \lor q_k]$。

提取 $q$ 则 $\prod_{\substack{Q \lor q_k}} \prod_{\substack{1\le i\le k}} a_i[p_i \lor p_k \land (q_i = Q)]$。

再设 $d_{k,(p,q)} = \prod_{\substack{1\le i\le k}} a_i[p_i \lor P \land (q_i = Q)]$。

则答案为 $\prod_{\substack{Q \lor q_k}} d_{k,(p_i,Q)} $。

所以可以预处理 $d$，$d_k-1$ 到 $d_k$ 的转移只有 $\sqrt {2^{20}}$。

所以时间复杂度为 $O({2^{10}}  n)$。

```cpp
const int N = 4e5+5,M = (1<<10);
int n,a[N],d[(1ll<<20)+5];
void solve(){
    cin >> n;
    For(i,1,n) cin >> a[i];
	For(i,0,(1<<20)) d[i] = 1;
    For(i,1,n){
        int p = a[i] >> 10;
		int q = (a[i] & (M-1));
        For(j,0,M-1){
            if((p&j)==p){
                d[(j<<10)|q] *= a[i];
				d[(j<<10)|q] %= mod;
            }
        }int ans = 1;
		For(j,0,M-1){
			if((q&j) == j){
				ans *= d[(p << 10)|j];
				ans %= mod;
			}
		}cout <<ans<<endl;
    } 
}
```

---

### 题解 12：ARC205E Subset Product Problem

- 作者：arrow_king（UID 536743）
- 发布时间：2025-09-10 09:25
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/hibtpxlg

简单的套路题。

考虑暴力，每次查询的时候枚举当前数的子集并求出前面所有等于这个值的积即可，修改的时候直接在表中修改。这样子修改复杂度 $O(1)$、查询复杂度 $O(V)$。

还有一种暴力，在每次修改的时候使用 $O(V)$ 的代价去把其所有超集的位置求出其高维前缀积，查询就可以 $O(1)$ 查询了，然而上述的暴力最坏复杂度都是 $O(nV)$，无法通过。

注意到这两种暴力的修改 / 查询复杂度相当不平衡，考虑平衡复杂度来取得更好的算法。

考虑将一个数分成 $B\cdot p+q$ 的形式，其中 $B$ 是选定的常数。我们设 $F_{S,T}$ 表示在之前出现过的数中所有 $p$ 是 $S$ 的子集且 $q$ 恰好为 $T$ 的数的个数，那么修改的时候对于一个给定的 $p$，其能贡献到的位置是其超集。现在我们已经求出了满足 $p^\prime$ 是 $p$ 的子集的数的积，现在我们只需要满足 $q^\prime$ 是 $q$ 的子集，直接暴力枚举即可。修改的时候枚举超集、查询的时候枚举子集，复杂度一个是 $O(B)$ 一个是 $O(V/B)$，平衡得到 $B=2^{10}$，总复杂度 $O(nB)$，可以通过。

```cpp
#include<iostream>
#include<cstdio>
#include<algorithm>
#include<cstring>
#include<vector>
#include<bitset>
#include<queue>
#include<map>
#include<set>
#include<unordered_map>
#include<random>
#include<chrono>
#include<cassert>
using namespace std;
#define il inline
#define ll long long
#define mkp make_pair
#define fi first
#define se second
#define getbit(x,y) (((x)>>(y))&1)
#define lowbit(x) ((x)&(-(x)))
#define popcnt __builtin_popcount
#define V 1024
#define N 400005
#define mod 998244353
typedef double db;
typedef pair<int,int> pii;
typedef pair<ll,ll> pll;
const ll INF=0x3f3f3f3f3f3f3f3fll;
const int inf=0x3f3f3f3f;
mt19937_64 rng(chrono::steady_clock::now().time_since_epoch().count());
il ll Rand(ll l,ll r) {return uniform_int_distribution<ll>(l,r)(rng);}
il ll read() {
	ll x=0;bool f=0;char c=getchar();
	while(!isdigit(c)) {if(c=='-') f=1;c=getchar();}
	while(isdigit(c)) {x=(x<<1)+(x<<3)+(c^48),c=getchar();}
	return f?-x:x;
}
ll n,a[N];
ll prod[V][V];
int main() {
	n=read();
	for(int i=1;i<=n;++i) a[i]=read();
	for(int i=0;i<V;++i) for(int j=0;j<V;++j) prod[i][j]=1;
	for(int i=1;i<=n;++i) {
		ll p=a[i]>>10,q=a[i]&((1<<10)-1);
		for(ll s=p;s<V;++s) if((s&p)==p) (prod[s][q]*=a[i])%=mod;
		ll res=1;
		for(ll t=0;t<=q;++t) if((t&q)==t) (res*=prod[p][t])%=mod;
		printf("%lld\n",res);
	}
	return 0;
}
```

ARC E 都能出 *2000 了，我们的 ARC div2 正在蒸蒸日下！

---

### 题解 13：题解：AT_arc205_e [ARC205E] Subset Product Problem

- 作者：EricWan（UID 377873）
- 发布时间：2025-09-09 17:49
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ucyk3z1d

IAKARC。

给定序列，求对于每一个位置的在这个位置及之前的是这个数的子集的数的和。

很典的 trick，$A_j$ 是 $A_i$ 的子集说明前 $10$ 位和后 $10$ 位都有子集关系。

枚举 $A_j$ 前 $10$ 位的母集，标记一下然后枚举 $A_i$ 后 $10$ 的子集即可。数据范围小，可以通过，复杂度 $O(N\sqrt A)$ 差不多是 $4\times10^8$ 中等常数可以通过。

代码非常好写：

```cpp
cin >> n;
for (int i = 0; i < 1024; i++)
    for (int j = 0; j < 1024; j++)
        s[i][j] = 1;
for (int i = 1; i <= n; i++) {
    cin >> a[i];
    int q = a[i] >> 10; // 前
    int h = a[i] & 1023; // 后
    for (int k = 0; k < 1024; k++)
        if ((k & q) == q)
            (s[k][h] *= a[i]) %= mod;
    ll ans = 1;
    for (int k = 0; k < 1024; k++)
        if ((k & h) == k)
            (ans *= s[q][k]) %= mod;
    cout << ans << endl;
}
```

闲话：第一次看见这个题想分块每个快 FMT（我也不知道是叫做 FMT 还是 FWT）做，但是倍卡常了。

---

### 题解 14：题解：AT_arc205_e [ARC205E] Subset Product Problem

- 作者：wrkwrkwrk（UID 292748）
- 发布时间：2025-09-09 16:16
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4f2med3j

注意到本题时间限制 6s，考虑按照大小 $B$ 分块。

块内贡献直接 $B^2$ 两两判断，块间使用 $V \log V$ 的高维前缀和处理，其中 $V=2^{20}$。

时间复杂度 $O(nB+\frac {nV \log V} {B})$，直接平衡得到复杂度是 $O(n\sqrt{V\log V})$。代码中设 $B=6000$，注意高维前缀和枚举位需要精细实现。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int B=6000;
int a[400005];
const int mod=998244353;
int ans[400005];
int calc[1ll<<20];
signed main(){
    ios::sync_with_stdio(false);
    cin.tie(0);cout.tie(0);
    int n;
    cin>>n;
    for(int i=1;i<=n;i++){
        cin>>a[i];
        ans[i]=1;
    }
    for(int i=1;i<=n;i+=B){
        fill(begin(calc),end(calc),1);
        int l=max(1,i),r=min(n,i+B-1);
        for(int i=l;i<=r;i++){
            for(int j=i;j<=r;j++){
                if((a[i]|a[j])==a[j]){
                    ans[j]=((long long)ans[j])*a[i]%mod;
                }
                
            }
            calc[a[i]]=(long long)(calc[a[i]])*a[i]%mod;
        }
        if(i+B<=n){
            for(int p=0;p<20;p++){
                for(int i=0;i<1ll<<19;i++){
                    int s=i&((1ll<<p)-1);
                    int pos=(i^s)<<1|s;
                    calc[pos|(1ll<<p)]=(long long)(calc[pos|(1ll<<p)])*calc[pos]%mod;
                }
            }
        }
        for(int j=i+B;j<=n;j++){
            ans[j]=(long long)ans[j]*calc[a[j]]%mod;
        }
    }
    for(int i=1;i<=n;i++){
        cout<<ans[i]<<'\n';
    }
    cout<<'\n';
    return 0;
}
```

[AC](https://atcoder.jp/contests/arc205/submissions/69084301) 记录。

---

### 题解 15：题解：AT_arc205_e [ARC205E] Subset Product Problem

- 作者：Cipher0128（UID 976634）
- 发布时间：2025-09-09 16:09
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/hqq9ov6v

朴素的暴力是记 $b_{i,s}$ 为前 $i$ 个数中是 $s$ 的子集的数的积，那么对于每个数枚举超集去更新后面的 $b$，答案就是 $b_{i,a_i}$。

考虑优化，发现枚举每个数是少不了的，就需要把值域的枚举降为 $\log V$ 或 $\sqrt V$。后者是可以的：把每个数的二进制拆成左右两部分，分别是 $a_i/1024,a_i\%1024$，这样就形成了一种映射关系。那么记 $d_{i,s,t}$ 表示前 $i$ 个数左半部分是 $s$ 的子集，右半部分恰为 $t$ 的数的积，这样更新时枚举左半部分的超集，算答案时枚举右半部分的子集，均为 $\sqrt V$。当然，$d$ 的第一维可以省掉。总复杂度 $n\sqrt V$。

```cpp
#include<bits/stdc++.h>
#define rd read()
#define ll long long
#define pb push_back
#define pi pair<int,int>
#define fs first
#define sc second
#define Cmul(a,b) (a=a*(b)%MD)
#define for_(a,b,c) for(int a=b;a<=c;++a)
using namespace std;
int n;
const int N=4e5+10,M=1050,MD=998244353;
int a[N];
pi e[N];
ll d[M][M];
inline ll read(){ll d=0,f=0;char ch=getchar();while(ch<'0'||ch>'9'){if(ch=='-')f=1;ch=getchar();}while(ch<='9'&&ch>='0'){d=(d<<1)+(d<<3)+ch-'0',d%=MD;ch=getchar();}return f?-d:d;}
int main(){
	n=rd;
	for_(i,1,n)a[i]=rd;
	for_(i,1,n)e[i]={a[i]/1024,a[i]%1024};
	for_(i,0,1024)for_(j,0,1024)d[i][j]=1;
	for_(i,1,n){
		ll res=1;
		for(int s=e[i].fs;s<1024;s=(s+1)|e[i].fs)Cmul(d[s][e[i].sc],a[i]);
		for(int s=e[i].sc;s;s=(s-1)&e[i].sc)Cmul(res,d[e[i].fs][s]);
		Cmul(res,d[e[i].fs][0]);
		printf("%lld\n",res);
	}
	return 0;
}
```

---

### 题解 16：AT_arc205_e 题解

- 作者：huangrenheluogu（UID 461359）
- 发布时间：2025-09-08 21:39
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/enrzbhi0

在线的 FWT 看起来不太可做。考虑分块，对于前 $10$ 个 bit，在统计答案的时候枚举子集，对于后 $10$ 个 bit，在插入的时候枚举超集。复杂度 $\mathcal{O}(n\sqrt V)$。


:::info[代码]
```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 4e5 + 5, mod = 998244353;
int n, x, buc[1024][1024], ans, s1, s2;
int main() {
    // freopen("data.in", "r", stdin);
    // freopen("code.out", "w", stdout);
    for(int s = 0; s < 1 << 10; s++) for(int t = 0; t < 1 << 10; t++) {
        buc[s][t] = 1;
    }
    scanf("%d", &n);
    while(n--) {
        scanf("%d", &x);
        s1 = x >> 10, s2 = x ^ (s1 << 10);
        for(int S = 1023 ^ s2, t = S; ; t = (t - 1) & S) {
            buc[s1][s2 | t] = 1ll * buc[s1][s2 | t] * x % mod;
            // cerr << "upd " << s1 << ' ' << (s2 | t) << ' ' << x << '\n';
            if(!t) break ;
        }
        ans = 1;
        for(int S = s1, t = S; ; t = (t - 1) & S) {
            ans = 1ll * ans * buc[t][s2] % mod;
            // cerr << "get " << t << ' ' << s2 << ' ' << buc[t][s2] << '\n';
            if(!t) break ;
        }
        printf("%d\n", ans);
        // cerr << "test " << buc[0][5] << '\n';
    }
    return 0;
}
```
:::

---

### 题解 17：题解：AT_arc205_e [ARC205E] Subset Product Problem

- 作者：___PatrickChen___（UID 608273）
- 发布时间：2025-09-08 19:10
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/50o6b43r

前置芝士：值域分块、少量集合论（主要是为了方便表示）。

**以下我们将数以二进制形式表示为一个集合。** 即：

若一个数二进制表示为 $(1001)_2$，那么它从低到高第 $1$ 位和第 $4$ 位为 $1$，则它表示集合 $\{1,4\}$。

> 由于符号 $\subset$ 存在歧义，下文用 $\subseteq$ 表示“包含于”，$\subsetneq$ 表示“真包含于”。

根据以上形式，题目要求的可以转化为以下形式：

$$\prod_{1\le i\le k,a_i \subseteq a_k}a_i$$

我们将每一个 $a_i$ 分成高 $10$ 位 $p_i$ 和低 $10$ 位 $q_i$，即 $a_i=p_i\times 2^{10}+q_i$。

下面我们进行值域分块。我们考虑依据 $q$（$p$ 也可以）对值域 $2^{20}$ 进行分块，每块 $1024$ 个数，共 $1024$ 块。

接下来我们考虑如何维护每一个块的信息。记 $f_{p,q}$ 为，高 $10$ 位 $p_i$ 满足 $p_i\subseteq p$，且低 $10$ 位 $q_i$ 满足 $q_i=q$ 的 $a_i$ 的乘积。即：

$$f_{p,q}=\prod_{1\le i\le n,p_i\subseteq p,q_i=q} a_i$$

接下来我们只需要实现插入操作和查询操作就可以求出答案了。

我们进行插入 $a_k$ 的操作时，我们只需要维护块内的信息，即枚举每个满足 $p_k \subseteq p$ 的 $p$（$p_k$ 的超集），而 $q_k$ 保持不变，然后更新 $f_{p, q_k}$。

进行查询操作的时候，我们查询满足条件的块，即枚举满足 $q\subseteq q_k$ 的 $q$（$q_k$）的子集，然后统计 $f_{p_k, q}$。

插入和查询复杂度均为 $O(2^{10})$，总时间复杂度为 $O(2^{10}n)$。

最后注意除了左移右移以外的位运算（或、与、异或）优先级小于逻辑符号，需要括号。

code:

```cpp
#include <bits/stdc++.h>
#define endl '\n'

using namespace std;

using ll = long long;

const ll N = 5e4 + 5, M = 1 << 10, P = 998244353;

int n;
ll f[M][M];// 分块数组

void init() {}

void solve()
{
	cin >> n;
	// 初始化
	for (int i = 0; i < 1 << 10; ++i)
	{
		for (int j = 0; j < 1 << 10; ++j)
			f[i][j] = 1;
	}
	for (int i = 1; i <= n; ++i)
	{
		ll x, p, q, res = 1;
		cin >> x;
		// 拆位
		p = x >> 10;
		q = x & ((1 << 10) - 1);
		// 插入，枚举 p 的超集
		for (int j = 0; j < 1 << 10; ++j)
		{
			if ((p | j) == j)
				(f[j][q] *= x) %= P;
		}
		// 查询，枚举 q 的子集
		for (int j = 0; j < 1 << 10; ++j)
		{
			if ((j | q) == q)
				(res *= f[p][j]) %= P;
		}
		cout << res << endl;
	}
}

int main()
{
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	cout.tie(nullptr);
	int _ = 1;
	// cin >> _;
	init();
	while (_--)
		solve();
	return 0;
}
```

---

