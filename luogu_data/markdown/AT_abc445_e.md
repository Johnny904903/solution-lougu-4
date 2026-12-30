# AT_abc445_e [ABC445E] Many LCMs

- 难度：提高+/省选−（difficulty=4）
- 标签：素数判断, 最大公约数 gcd
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc445_e

## 题目描述

给定长度为 $N$ 的正整数序列 $A=(A_1,A_2,\dots,A_N)$。

对于 $k=1,2,\dots,N$，请求出在 $A$ 中**去掉 $A_k$ 后剩余 $N-1$ 个元素的最小公倍数**对 $998244353$ 取模的结果。

给定 $T$ 组测试数据，请分别求出每组数据的答案。

## 输入格式

输入将从标准输入按以下格式给出：

> $T$
> 
> $\mathrm{case}_1$
> 
> $\mathrm{case}_2$
> 
> $\vdots$
> 
> $\mathrm{case}_T$

这里 $\mathrm{case}_i$ 表示第 $i$ 个测试用例的输入。
每个测试用例按以下格式给出：

> $N$
>
> $A_1$ $A_2$ $\cdots$ $A_N$

## 输出格式

请按以下格式输出：

> $ \mathrm{answer}_1 $
> 
> $ \mathrm{answer}_2 $
> 
> $ \vdots $
> 
> $ \mathrm{answer}_T $

这里 $ \mathrm{answer}_i $ 表示第 $i$ 个测试用例对应的输出。
对于每个测试用例，请按如下方式输出：

设将 $A$ 中去掉 $A_k$ 后剩下 $N-1$ 个元素的最小公倍数对 $998244353$ 取模的结果为 $L_k$。
此时请按以下格式输出：

> $ L_1 $   $ L_2 $   $ \cdots $   $ L_N $

## 样例

### 样例输入 #1

```text
3
5
9 12 25 8 15
8
592 26 167 912 171 321 327 651
10
9566582 2785103 1924635 359502 6912831 4893928 2820155 5071742 1836019 9037883
```

### 样例输出 #1

```text
600 1800 360 900 1800
447582749 506009091 523568328 588652065 196217355 471970745 921220985 738745385
747032704 756838459 344127037 146466685 159487731 555429485 826726159 884617928 322846201 298477407
```

## 提示

### 样例解释 1

对于第一个测试用例，结果如下：

- 数组 $A$ 中去掉 $A_1$ 后剩余 $N-1$ 个元素为 $12,25,8,15$，它们的最小公倍数为 $600$。
- 数组 $A$ 中去掉 $A_2$ 后剩余 $N-1$ 个元素为 $9,25,8,15$，它们的最小公倍数为 $1800$。
- 数组 $A$ 中去掉 $A_3$ 后剩余 $N-1$ 个元素为 $9,12,8,15$，它们的最小公倍数为 $360$。
- 数组 $A$ 中去掉 $A_4$ 后剩余 $N-1$ 个元素为 $9,12,25,15$，它们的最小公倍数为 $900$。
- 数组 $A$ 中去掉 $A_5$ 后剩余 $N-1$ 个元素为 $9,12,25,8$，它们的最小公倍数为 $1800$。

### 数据范围

- $1 \leq T \leq 10^5$。
- $2 \leq N \leq 2 \times 10^5$。
- $1 \leq A_i \leq 10^7$。
- 输入全部为整数。
- 单个输入中包含的所有测试用例的 $N$ 之和不超过 $2 \times 10^5$。

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：题解：AT_abc445_e [ABC445E] Many LCMs

- 作者：tuntunQwQ（UID 1360328）
- 发布时间：2026-02-16 12:13
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/ihofls58

[幻影忍者前情提要](https://www.luogu.com.cn/discuss/1249538)

一堆数的 lcm 其实就是将所有出现过的质因数指数取最大值乘起来的结果。我们删掉一个数 $x$，那么它对 lcm 的影响就是：

对于所有 $x$ 的质因数，如果它在 $x$ 里的指数是最大的且在其他数里的指数都比这个小，则这个质因子的指数会由最大值变为次大值。

我们先对每个数分解质因数，可以提前预处理每个数的最小质因子再筛。

将出现过的所有质因数存进结构体，记录其最大指数、次大指数、最大指数出现了几次。

我们先求出全局的 lcm，然后枚举 $i$，遍历 $a_i$ 的所有质因数，如果一质因数 $p$ 在 $a_i$ 里的指数等于最大值，那么位置 $i$ 的答案应该除以 $p^{ma1}$ 再乘以 $p^{ma2}$，其中 $ma1$ 表示最大值，$ma2$ 表示次大值。

每个数最多有 $9$ 个不同的质因数，算上快速幂，$9n\log 998244353≈5\times 10^7$，可以通过。


代码如下，可供参考：

```cpp
#include<bits/stdc++.h> 
using namespace std;
typedef long long ll;
const int N=5e5+10,M=1e7+10,P=998244353;
int n,a[N],mpri[M],pri[M],tot,itot,c[M];bool vis[M],mp[M];
struct Node{
	int ma1,cnt1,ma2,num;
}info[M];
void init(){
	mpri[0]=mpri[1]=1;
	for(int i=2;i<=M-10;i++){
		if(!mpri[i]){
			mpri[i]=i;
			pri[++tot]=i;
		}
		for(int j=1;j<=tot;j++){
			if(pri[j]>mpri[i]||1ll*i*pri[j]>M-10)break;
			mpri[i*pri[j]]=pri[j];
		}
	}
}
int qp(int a,int b){
	int res=1;
	while(b){
		if(b&1)res=1ll*res*a%P;
		a=1ll*a*a%P;
		b>>=1; 
	}
	return res;
}
void solve(){
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>a[i];
	}
	vector<pair<int,int> > fac[n+10];
	itot=0;
	for(int i=1;i<=n;i++){
		int x=a[i];
		while(x>1){
			int p=mpri[x],e=0;
			while(x%p==0)x/=p,e++;
			fac[i].push_back({p,e});
			if(!mp[p]){
				mp[p]=1;
				info[++itot]={0,0,0,p};
				c[p]=itot;
			}
			if(e>info[c[p]].ma1)info[c[p]].ma2=info[c[p]].ma1,info[c[p]].ma1=e,info[c[p]].cnt1=1;
			else if(e==info[c[p]].ma1)++info[c[p]].cnt1;
			else if(e>info[c[p]].ma2)info[c[p]].ma2=e;
		}
	}
	int lcm=1;
	for(int i=1;i<=itot;i++){
		Node t=info[i];
		lcm=1ll*lcm*qp(t.num,t.ma1)%P;
	}
	for(int i=1;i<=n;i++){
		int res=lcm;
		for(auto& it:fac[i]){
			int p=it.first,e=it.second;
			Node t=info[c[p]];
			mp[p]=0;
			if(e==t.ma1&&t.cnt1==1){
				res=1ll*res*qp(p,P-1-t.ma1+t.ma2)%P;
			}
		}
		cout<<res<<' ';
	}
	cout<<'\n';
}
signed main(){
	init();
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	int T;cin>>T;
	while(T--){solve();}
    return 0;
}
```

---

### 题解 2：题解：AT_abc445_e [ABC445E] Many LCMs

- 作者：Pyrf_uqcat（UID 1137860）
- 发布时间：2026-02-16 13:34
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/ao8ollw4

对于每个数，我们可以先将其分解质因数并记录。记录 $a_1$ 到 $a_n$ 中每个质数出现的最大次数与次大次数。

先计算出 $a_1$ 到 $a_n$ 的最小公倍数，再对于每个 $a_i$，求出删除 $a_i$ 之后的影响，撤销其贡献即可。

对于求出 $a_i$ 的贡献：

考虑到前面分解过 $a_i$ 的质因数，讨论每个质数的出现次数。

如果为记录过的最大次数，则最小公倍数就会除以当前质数的最大次数减最小次数的差次方。因为原本最小公倍数关于这个质数的贡献由 $a_i$ 决定，$a_i$ 被删除后就依赖于这个质数出现次数的次大值。

如果不是最大出现次数，则删除 $a_i$ 后，最小公倍数关于这个质数的值不受影响。

依次修改并输出每次修改后的最小公倍数即可。

---

### 题解 3：题解：AT_abc445_e [ABC445E] Many LCMs

- 作者：ForgetOIDuck（UID 464712）
- 发布时间：2026-02-15 22:21
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/9pyof0dy

![](https://cdn.luogu.com.cn/upload/image_hosting/f6b0eyh4.png)

![](https://cdn.luogu.com.cn/upload/image_hosting/qt39y26q.png)

![](https://cdn.luogu.com.cn/upload/image_hosting/d807tlr1.png)

笑点自寻。

#### 题意

给定长为 $n$ 的序列 $a$，对于每个 $i$，求去掉 $a_i$ 以外所有数的 $\operatorname{lcm}$，对 $998244353$ 取模。$T$ 组数据。

$T\le 10^5$，$\sum n\le 2\times10^5$，$a_i\le 10^7$。

#### 思路

想想单纯的求所有数 $\operatorname{lcm}$ 怎么做。记值域为 $V$。

显然对每个 $a_i$ 进行质因数分解，记 $pr_i$ 表示值域内第 $i$ 小的质数，$C_{i,j}$ 表示质因数分解后第 $i$ 个质数在 $a_j$ 中的次数，则在 $\operatorname{lcm}$ 中 $pr_i$ 的次数是所有 $C_{i,j}$ 的关于 $j$ 的 $\max$。那么在实际计算中我们只需要存储 $mx_i$ 表示第 $i$ 个质数在所有 $a_j$ 中最大的次数即可。

现在删掉某个 $a_j$ 又会对答案造成什么影响？我们对每个质数 $pr_i$ 单独考虑。如果 $a_j$ 在所有序列中的数中 $pr_i$ 次数并不是最多的那就毫无影响。否则删掉这个会导致 $pr_i$ 在 $\operatorname{lcm}$ 中次数从最大变成次大。

在实际计算中我们只需再多存储一个 $mx2_i$ 表示第 $i$ 个质数在所有 $a_j$ 中非严格次大的次数。我们枚举质数 $pr_i$，给自己 $mx_i$ 所在位置打一个标记，我们计算删去 $a_i$ 的 $\operatorname{lcm}$ 时要把次数换成次大。

然而有多测怎么办？值域大小与多测次数是不挂钩的。考虑到只有 $n$ 总大小不变，我们只枚举出现过的质数进行打标记。容易发现单独一个位置能够贡献的不同质数种类并不会太多，至多 $8$ 个，因为 $2\times3\times5\times7\times11\times13\times17\times19=9699690\approx 10^7$。

这样的时间复杂度是多少呢？预处理出所有质数使用线性筛是 $O(V)$ 的；质因数分解我们只需枚举所有 $\le \sqrt V$ 的质数，剩下至多一个 $>\sqrt V$ 的大质数单独处理，这样是 $O(n\pi(\sqrt V))=O(\dfrac{n\sqrt V}{\ln V})$ 的（这里的 $\pi$ 函数指值域内质数个数，$\pi(x)\approx \dfrac{x}{\ln x}$）；打标记需要使用乘法逆元，这样是 $O(n\log mod)$ 的，带一个 $8$ 的常数。加起来就是 $O(能过)$。

#### 代码

精细实现可以跑得飞快。

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const ll mod = 998244353;
const int V = 10000002;
int n, pr[700002], T, len, a[200002], ans[200002], id[10000002], mx2[700002];
bitset<10000002> f;
vector<int> p;
pair<int, int> mx[700002];
inline ll qmi(int x, int y) {
	ll res = 1;
	while (y) res = res * (y & 1 ? x : 1) % mod, x = 1ll * x * x % mod, y >>= 1;
	return res;
}
int main() {
	ios::sync_with_stdio(0);
	cin.tie(0), cout.tie(0);
	cin >> T;
	for (int i = 2; i <= V; i ++ ) {
		if (! f[i]) pr[++ len] = i, id[i] = len;
		for (ll j = 1; j <= len && i * pr[j] <= V; j ++ ) {
			f[i * pr[j]] = 1;
			if (i % pr[j] == 0) break;
		}
	}
	f.reset();
	while (T -- ) {
		cin >> n;
		p.clear();
		for (int i = 1; i <= n; i ++ ) {
			cin >> a[i]; ans[i] = 1;
			for (int j = 1; j <= len && pr[j] * pr[j] <= a[i]; j ++ ) {
				if (a[i] % pr[j]) continue;
				int c = 0;
				if (! f[j]) p.push_back(j), f[j] = 1;
				while (a[i] % pr[j] == 0) c ++, a[i] /= pr[j];
				if (c > mx[j].second) mx2[j] = mx[j].second, mx[j] = {i, c};
				else if (c > mx2[j]) mx2[j] = c;
			}
			if (a[i] == 1) continue;
			int aid = id[a[i]]; // 单独的大质数 
			if (! f[aid]) p.push_back(aid), f[aid] = 1;
			if (1 > mx[aid].second) mx2[aid] = mx[aid].second, mx[aid] = {i, 1};
			else if (1 > mx2[aid]) mx2[aid] = 1;
		}
		ll s = 1; // 这个是啥都不删的 lcm 
		for (int i : p) {
			s = s * qmi(pr[i], mx[i].second) % mod;  
			ans[mx[i].first] = ans[mx[i].first] * qmi(pr[i], mx[i].second - mx2[i]) % mod; // ans[i] 相当于删掉 a[i] 后 lcm 会除以多少 
			f[i] = 0;
			mx[i] = {0, 0}, mx2[i] = 0; // 枚举完清空 
		}
		for (int i = 1; i <= n; i ++ ) cout << qmi(ans[i], mod - 2) * s % mod << " ";
		cout << "\n";
	}
}
```

---

### 题解 4：题解：AT_abc445_e [ABC445E] Many LCMs

- 作者：_Love_Cat_（UID 1042986）
- 发布时间：2026-02-16 09:32
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/j878p8nw

## 题目大意
给定一个长度为 $N$ 的序列 $A$。对于每一个 $i \ (1 \le i \le N)$，求移除 $A_i$ 后，序列剩余元素的 $\text{LCM}$（最小公倍数）。由于结果可能很大，请对 $998244353$ 取模。

## 思路分析
### 1. LCM 的本质

根据算术基本定理，任意正整数 $x$ 可以唯一分解为质因数乘积的形式：

$$
x = \prod_{p} p^{c_p}
$$

对于一组数的 $\text{LCM}$，其值由每个质因数在这些数中出现的**最大幂次**决定。即：

$$
\text{LCM}(a_1, a_2, \dots, a_n) = \prod_{p} p^{\max(c_p(a_1), c_p(a_2), \dots, c_p(a_n))}
$$

### 2. 删除元素的影响
题目要求删除 $A_i$ 后的 $\text{LCM}$。我们对比删除前后的变化：
*   **删除前** ：所有数的 $\text{LCM}$，每个质因数 $p$ 的幂次为全局最大值，记为 $mx1_p$。
*   **删除后** ：去掉了 $A_i$ 的贡献。
    *   如果 $A_i$ 中质因数 $p$ 的幂次 $c_p(A_i) < mx1_p$，说明 $A_i$ 不是决定 $p$ 的最大幂次的关键元素，删除它不影响 $p$ 在 $\text{LCM}$ 中的幂次。
    *   如果 $A_i$ 中质因数 $p$ 的幂次 $c_p(A_i) = mx1_p$，说明 $A_i$ 贡献了最大幂次。删除后，$p$ 的幂次应当降为全局**次大值**，记为 $mx2_p$。
**关键点**：我们需要预处理出所有质因数在所有 $A_i$ 中出现的最大幂次 $mx1$ 和次大幂次 $mx2$。

### 3. 具体做法
#### 预处理质因数分解
由于 $A_i \le 10^7$，我们可以使用 **线性筛（欧拉筛）** 预处理出 $[2, 10^7]$ 范围内每个数的最小质因数（SPF，Smallest Prime Factor）。利用 SPF 可以在 $O(\log A_i)$ 的时间内对每个 $A_i$ 进行质因数分解。
#### 统计 $mx1$ 和 $mx2$
使用 `map<int, int>` 或数组（如果空间允许，map 更安全且通过本题足够）记录每个质因数的最大和次大幂次。遍历序列 $A$，对每个数分解质因数，更新对应质因数的 $mx1$ 和 $mx2$。
更新逻辑如下：
*   若当前幂次 $cnt > mx1_p$，则 $mx2_p \leftarrow mx1_p$，$mx1_p \leftarrow cnt$。
*   否则若 $cnt > mx2_p$，则 $mx2_p \leftarrow cnt$。
#### 计算答案
首先计算不删除任何元素时的总 $\text{LCM}$。
然后遍历每个 $i$，尝试删除 $A_i$：
初始答案为总 $\text{LCM}$。对于 $A_i$ 的每个质因数 $p$：
*   若 $c_p(A_i) = mx1_p$，说明删除后该质因数的幂次会改变。我们需要将总 $\text{LCM}$ 中的 $p^{mx1_p}$ 变为 $p^{mx2_p}$。这等价于除以 $p^{mx1_p - mx2_p}$。
*   在模意义下，除法转换为乘以逆元。即乘以 $p^{mx1_p - mx2_p}$ 的逆元。利用费马小定理，$a$ 的逆元为 $a^{mod-2}$。
### 4. 复杂度分析
*   **时间复杂度**：
    *   预处理线性筛：$O(MAXA)$，其中 $MAXA = 10^7$。
    *   分解质因数：每个数分解复杂度 $O(\log A_i)$，总共 $O(N \log A_{\max})$。
    *   计算答案：对每个数遍历其质因数并计算快速幂，总共 $O(N \log A_{\max} \cdot \log mod)$。
    *   总时间复杂度约为 $O(MAXA + N \log A_{\max} \log mod)$，可以通过本题。
*   **空间复杂度**：$O(MAXA)$ 用于存储 `spf` 数组。
## 代码实现
```cpp
#include <bits/stdc++.h>
using namespace std;
const int mod = 998244353;
const int MAXA = 10000000;
typedef long long ll;
int n, a[200005];
int spf[MAXA + 1]; // spf[i] 存储 i 的最小质因数
vector<int> primes;
bool vis[MAXA + 1];
// 线性筛预处理最小质因数
void init()
{
    for (int i = 2; i <= MAXA; i ++ )
    {
        if (!vis[i])
        {
            primes.push_back(i);
            spf[i] = i; // 质数的最小质因数为自己
        }
        
        for (int p : primes)
        {
            if(i * p > MAXA) break;
            vis[i * p] = true;
            spf[i * p] = p; // 记录最小质因数
            if(i % p == 0) break;
        }
    }
}
// 快速幂取模
ll qpow(ll a, ll b)
{
    ll cur = 1;
    while (b)
    {
        if (b & 1) cur = cur * a % mod;
        a = a * a % mod;
        b >>= 1;
    }
    return cur;
}
int main()
{
    // 加速 IO
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    
    init(); // 预处理
    
    int T;
    cin >> T;
    
    while (T -- )
    {
        cin >> n;
        
        // mx1[p]: 质因数 p 在所有数中出现的最大幂次
        // mx2[p]: 质因数 p 在所有数中出现的次大幂次
        map<int, int> mx1, mx2;
        
        for (int i = 1; i <= n; i ++ )
        {
            cin >> a[i];
            int x = a[i];
            
            // 利用 spf 进行质因数分解
            while (x != 1)
            {
                int p = spf[x];
                int cnt = 0;
                
                while (x % p == 0)
                {
                    cnt ++ ;
                    x /= p;
                }
                
                // 更新最大幂次和次大幂次
                if(cnt > mx1[p])
                {
                    mx2[p] = mx1[p];
                    mx1[p] = cnt;
                }
                else if(cnt > mx2[p]) 
                {
                    mx2[p] = cnt;
                }
            }
        }
        
        // 计算全局 LCM
        ll LCM = 1;
        for (auto mx : mx1)
        {
            LCM = LCM * qpow(mx.first, mx.second) % mod;
        }
        
        // 处理每个询问
        for (int i = 1; i <= n; i ++ )
        {
            int x = a[i];
            ll ans = LCM;
            
            // 再次分解 a[i]，判断哪些质因数受到了影响
            while (x != 1)
            {
                int p = spf[x];
                int cnt = 0;
                
                while (x % p == 0)
                {
                    cnt ++ ;
                    x /= p;
                }
                
                // 如果当前数贡献了最大幂次，则需要修正
                if (cnt == mx1[p])
                {
                    // 修正后幂次变为 mx2[p]
                    // 需要除掉 p^(mx1[p] - mx2[p])
                    // 即乘以 p^(mx1[p] - mx2[p]) 的逆元
                    int diff = mx1[p] - mx2[p];
                    ans = ans * qpow(qpow(p, diff), mod - 2) % mod;
                }
            }
            
            cout << ans << " ";
        }
        
        cout << "\n";
    }
    
    return 0;
}
```

---

### 题解 5：题解：AT_abc445_e [ABC445E] Many LCMs

- 作者：Beacon_wolf（UID 690669）
- 发布时间：2026-02-16 17:55
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/paxuukd0

考虑去除一个数对最小公倍数的影响，显然只有当如果去掉的数在其质因子 $p$ 上的指数是所有数中最大的，或是唯一的含 $p$ 的数时，对最小公倍数才有影响。对于第一种情况，将 $p$ 的指数替换为第二大的即可；对于第二种情况，就要把最小公倍数中的因子 $p$ 除干净。

注意到计算完再取模会爆 long long，所以我们需要一边计算一边取模，用到除法的时候乘上其逆元即可。

[AC Code](https://atcoder.jp/contests/abc445/submissions/73335404)

---

### 题解 6：AT_abc445_e

- 作者：jojo222（UID 1046434）
- 发布时间：2026-02-17 19:28
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/7p2nkl9k

为什么分块不能过！

考虑去掉一个数的过程，如果它的一个质因子的指数是最大的，去掉它后 $\operatorname{lcm}$ 的这个指数就会变成次大的。

这样，我们就得到了一个做法：分解每个数，记录下每个质因子最大和次大的，先算出所有数的 $\operatorname{lcm}$，再遍历每个数，如果它的一个质因子的指数是最大的，那么去掉这个数后的 $\operatorname{lcm}$ 就是原来的 $\operatorname{lcm}$ 除以这个质因子的指数差次方。

[代码](https://atcoder.jp/contests/abc445/submissions/73353329)。

---

### 题解 7：题解：AT_abc445_e [ABC445E] Many LCMs

- 作者：Ashankamiko（UID 1101262）
- 发布时间：2026-02-17 00:49
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/r0h32zyf

QAQ，赛时没写埃氏筛优化，痛失 $450$ 分。
## 题意
给定 $N$ 个数，求把第 $i$ 个数删除后，剩下的 $N-1$ 个数的最小公倍数。
## 思路
### 前置
费马小定理：若 $p$ 是质数，那么 $a^p \equiv a \pmod{p}$。
### 求所有数的最小公倍数
最小公倍数：把所有数拆分成若干个质数相乘，然后取每个质数 $a$ 在原本的数中拆分后的最高指数 $p$，然后最小公倍数就是这些 $a^p$ 相乘的结果。

例如：计算 $4$ 和 $18$ 的最小公倍数：$4=2^2$，$6=2 \times 3^2$，出现了质数 $2$ 和 $3$，$2$ 的最高指数是 $2$，$3$ 的最高指数是 $2$，所以 $4$ 和 $18$ 的最小公倍数为 $2^2 \times 3^2=36$。

另外一种计算 $x$ 和 $y$ 的最小公倍数的方法是 $x \div \gcd(x,y) \times y$，但是这题要求取模，取模后会破坏整除的性质，所以这种方法不行。
### 求删除某个数后的最小公倍数
最小公倍数和质数及其质数有关，所以我们只需要考虑删除的数拆分后的结果。对于某个质数 $a$，有两种情况：
1. 其指数是唯一并且最高的指数，最小公倍数需要降次，降的次数为最高指数减次高指数。设降的次数为 $d$，那么此时的最小公倍数应该除以 $a^p$，也就相当于乘 $a^{-p}$。
2. 其指数不是最高的指数或最高指数不唯一，那么最小公倍数不变。

所以对于每个数，都分解成若干个质因数相乘，然后按上述方法计算删除后的最小公倍数即可。

但是这里面有个问题，取模后没有整除性质了，所以需要用到费马小定理。

假设这 $n$ 个数的最小公倍数为 $Lcm$。

那么 $Lcm \times a \equiv Lcm \times a^{p}\pmod{p}$，$p$ 是质数。

这两个数同余意味着 $Lcm \gets Lcm \times a^{p-1}$ 也不影响答案。

然后在模 $p$ 意义下，$Lcm \gets Lcm \times a^{p-1}$ 就等于 $Lcm \gets Lcm \div a$，而且还不破坏整除性质。

所以 $Lcm$ 的降次就是 $Lcm \gets Lcm \times a^{mod-1-d}$。

分解质因数就用时间复杂度为 $O(\sqrt n)$ 的试除法就行。

时间复杂度：$O(n \sqrt n \log n)$，这里把 $n$ 全部加起来算，最慢约为 $1.5 \times 10^9$，TLE。

于是很容易想到先筛出每个数的最小质因子，然后就不用试除法了，时间复杂度 $O(\log n)$。

总时间复杂度：$O(n \log^2 n)$，最慢约为 $6 \times 10^7$。
## AC 代码
```cpp
#include <bits/stdc++.h>
using namespace std;
#define in cin
#define out cout
#define int long long
#define ios ios::sync_with_stdio(false), in.tie(nullptr), out.tie(nullptr)
const int N = 2e5 + 5, X = 1e7 + 5, mod = 998244353;
int n, a[N], b[N], minx[X];
void init() {
	minx[1] = 1;
	for (int i = 2; i < X; i++)
		if (minx[i] == 0)
			for (int j = i; j < X; j += i)
				if (minx[j] == 0)
					minx[j] = i;
}
int quickpow(int x, int y) {
	int res = 1;
	while (y) {
		if (y & 1)
			res *= x, res %= mod;
		y >>= 1, x *= x, x %= mod;
	}
	return res;
}
int gcd(int x, int y) {
	while (true) {
		if (x > y)
			x %= y;
		else
			y %= x;
		if (x == 0)
			return y;
		else if (y == 0)
			return x;
	}
} //这三个函数都很模板了
unordered_map <int, int> mp1, mp2; //mp1[x]表示质数x的最高指数，mp2是次高
void solve() {
	in >> n;
	int res = 1;
	mp1.clear(), mp2.clear();
	for (int i = 1; i <= n; i++) {
		in >> a[i];
		int x = a[i];
		while (x ^ 1) { //x!=1
			int cnt = 0, j = minx[x];
			while (x % j == 0)
				x /= j, cnt++; //拆分质因数&统计指数
			if (mp1[j] < cnt) //更新最高
				mp2[j] = mp1[j], mp1[j] = cnt;
			else if (mp2[j] < cnt) //更新次高
				mp2[j] = cnt;
		}
	}
	for (auto [x, y] : mp1)
		res = res * quickpow(x, y) % mod; //不破坏整除性质的情况下计算lcm
	for (int i = 1; i <= n; i++) {
		int ans = res, x = a[i];
		while (x ^ 1) {
			int cnt = 0, j = minx[x];
			while (x % j == 0)
				cnt++, x /= j;
			if (cnt == mp1[j] && mp1[j] > mp2[j]) //j是唯一且最高的指数，对lcm降次
				ans = ans * quickpow(j, mod - 1 - mp1[j] + mp2[j]) % mod; //运用费马小定理在不破坏整除性质的情况下降次
		}
		out << ans << ' ';
	}
	out << '\n';
}
signed main() {
	ios;
	int t;
	in >> t;
	init(); //筛每个数的最小质因子
	while (t--)
		solve();
	return 0;
}
```

---

### 题解 8：题解：AT_abc445_e [ABC445E] Many LCMs

- 作者：_CuteRalsei_（UID 1293987）
- 发布时间：2026-02-16 11:38
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4rxs7gu9

第一眼：线段树。

然后发现 $\operatorname{lcm}$ 巨大，无法维护。

于是我们考虑拆掉 $\operatorname{lcm}$。

由[唯一分解定理](https://zhuanlan.zhihu.com/p/1895919839937287843)，假设 $a_i=\prod\limits_{j=1}^kp_{j}^{x_{i,j}}$，那么 $\operatorname{lcm}(a)=\prod\limits_{j=1}^kp_{j}^{\max\limits_{i=1}^n x_{i,j}}$。其中 $p_j$ 是第 $j$ 小的为 $a$ 中任意一个数的质因数的数。

于是我们考虑，如果删掉一个数 $a_i$，对于其中一个质因子 $p_j$：
1. $x_{i,j}=\max\limits_{t=1}^n x_{t,j}$，即 $x_{i,j}$ 是 $p_j$对应的指数中的最大值，设 $x'$ 为 $p_j$ 对应的的指数中的**非严格**次大值，那么 $\operatorname{lcm(a)}$ 变为原来的 $\dfrac{1}{p_j^{x_{i,j}-x'}}$。
2. $x_{i,j}\neq\max\limits_{t=1}^n x_{t,j}$，对答案无影响。

[AC 记录](https://atcoder.jp/contests/abc445/submissions/73362119)。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int maxn=2e6+10,V=1e7+1;
int a[maxn],s[V];//最大，非严格次大
unordered_map<int,int> ma,sa;
unordered_map<int,int> mp[maxn];//π(n)*n
void init(){
    for(int i=0;i<V;i++)s[i]=i;
    for(int i=2;i*i<V;i++){
        if(s[i]==i){//prime
            for(int j=2;i*j<V;j++){
                s[i*j]=min(s[i*j],i);
            }
        }
    }
    
}
const int mod=998244353;
constexpr int qpow(int a,int b){
    if(b==0)return 1;
    if(b==1)return a;
    int h=qpow(a,b>>1)%mod;
    return h*h%mod*(b&1?a:1)%mod;
}
constexpr int inv(int x){//1/x
    return qpow(x,mod-2);
}
void solve(){
    int n;
    cin>>n;
    for(int i=1;i<=n;i++)cin>>a[i],mp[i].clear();
    ma.clear();
    sa.clear();
    for(int i=1;i<=n;i++){
        int x=a[i];
        while(x>1){
            int spf=s[x],pow=0;
            while(!(x%spf)){
                pow++;
                x/=spf;
            }
            mp[i][spf]=pow;
        }
    }
    for(int i=1;i<=n;i++){
        for(auto [p,pow]:mp[i]){
            if(pow>=ma[p]){
                sa[p]=ma[p];
                ma[p]=pow;
            }
            else if(pow>sa[p]){
                sa[p]=pow;//非严格
            }
        }
    }
    int LCM=1;
    for(auto [p,pow]:ma){
        LCM*=qpow(p,pow);
        LCM%=mod;
    }
    for(int i=1;i<=n;i++){
        int ans=LCM;
        for(auto [p,pow]:mp[i]){
            if(pow==ma[p]){
                int lower=ma[p]-sa[p];
                ans*=inv(qpow(p,lower));
                // cout<<"lower="<<lower<<endl;
                // cout<<"inv="<<inv(qpow(p,lower))<<endl;
                ans%=mod;
            }
        }
        cout<<ans<<' ';
    }
    cout<<endl;
}
#define endl '\n'
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0);cout.tie(0);
    init();
    int T;
    cin>>T;
    while(T--){
        solve();
    }

}

```
:::warning[卡常提示]
尽量不用 `map<int,int>` 及 `unordered_map<int,int>`，尽量使用数组。

否则你会得到：

![](https://cdn.luogu.com.cn/upload/image_hosting/6ir077ti.png)

:::

---

### 题解 9：题解：AT_abc445_e [ABC445E] Many LCMs

- 作者：maxiaomeng（UID 588753）
- 发布时间：2026-02-16 14:11
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/r3a9l6ph

# 题意
给定一个数组 $a\ (1\le a_i\le 10^7)$，对于每个下标 $i$，输出除了 $a_i$ 外 $a$ 中所有数的 LCM，对 $998244353$ 取模。
# 做法
考虑 LCM 的本质：每种质因数的指数取最大值。由于 $1\le a_i\le 10^7$，可使用埃氏筛对 $a_i$ 质因数分解。由于每个质因数至少为 $2$，$a_i$ 的质因数最多只有 $\log a_i$ 个。

然后可以使用桶维护 LCM。每加入一个数时，对对应质因数的个数取 $\max$，每次取 $\max$ 若增加 $k$ 个质因数 $p$，则将答案乘以 $k$ 次 $p$（连快速幂都不用）。这样可以支持**加入单个数**，但不支持**删除或合并**。

既然是去掉某一个数，而又不支持删除或合并的，果断**缺一分治**（模板题 [CF1442D](https://www.luogu.com.cn/problem/solution/CF1442D)）！

步骤如下：
1. 假设考虑 $[l,r]$ 区间。
2. 若 $l=r$，则缺 $l$ 的局面已形成，获取答案。
3. 否则平分为两个区间：左区间 $[l,mid]$ 和右区间 $[mid+1,r]$。
4. 加入左区间的所有数。
5. 递归右区间。
6. 回滚到步骤 4 前。
7. 加入右区间的所有数。
8. 递归左区间。

可以发现难点在于回滚。分治 $[l,r]$ 只会影响这个区间中所有数的质因数，最多只有 $(r-l+1)\log a_i$ 个。使用一个局部 `vector` 存下这些数的下标和它们原来的值，并备份之前的答案。回滚时再用备份回滚即可。

时间复杂度 $O(n\log n\log a_i)$，空间复杂度 $O(n\log a_i)$，可过。

**注意多测清空**。
:::success[code]
```cpp
#include<bits/stdc++.h>
#define pr pair<int,int>
#define fi first
#define se second
#define endl '\n'
using namespace std;
const int N=200005,M=10000005,mod=998244353;
int t,n,a[N],p[M],res,ans[N],c[M];
vector<pr>g[N]; // 存储质因数
inline void add(int x){ // 加入一个数
	for(auto i:g[x]){ // 枚举质因数
		int z=max(c[i.fi],i.se); // 取 max
		for(int j=c[i.fi]+1;j<=z;j++)res=1ll*res*i.fi%mod; //更新答案
		c[i.fi]=z;
	}
}
void recur(int l,int r){
	if(l==r){ // 递归边界
		ans[l]=res; // 获取答案
		return;
	}
	int tres=res;
	vector<pr>e; // 回滚 vector
	for(int i=l;i<=r;i++){ // 存储可能被修改的下标
		for(auto j:g[i]){
			e.emplace_back(j.fi,c[j.fi]);
		}
	}
	int mid=l+r>>1;
	for(int i=l;i<=mid;i++)add(i); // 加入左区间
	recur(mid+1,r); // 递归右区间
	for(auto i:e){ // 回滚
		c[i.fi]=i.se;
	}
	res=tres;
	for(int i=mid+1;i<=r;i++)add(i); // 加入右区间
	recur(l,mid); // 递归左区间
}
inline void solve(){
	res=1;
	cin>>n;
	for(int i=1;i<=n;i++)cin>>a[i],g[i].clear();
	for(int i=1;i<=n;i++){ // 分解
		int t=a[i];
		while(t!=1){
			int pt=p[t],c=0;
			while(t%pt==0){
				++c;
				t/=pt;
			}
			g[i].emplace_back(pt,c);
		}
	}
	recur(1,n); // 分治
	for(int i=1;i<=n;i++)cout<<ans[i]<<' ';
	cout<<'\n';
	for(int i=1;i<=n;i++){ // 清空
		for(auto j:g[i]){
			c[j.fi]=0;
		}
	}
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	for(int i=2;i*i<=10000000;i++){ // 筛
		if(!p[i]){
			for(int j=i+i;j<=10000000;j+=i){
				if(!p[j])p[j]=i;
			}
		}
	}
	for(int i=2;i<=10000000;i++)if(!p[i])p[i]=i;
	cin>>t;
	while(t--)solve(); // 多测
	return 0;
}
```
:::

---

### 题解 10：题解：AT_abc445_e [ABC445E] Many LCMs

- 作者：lzdll（UID 925129）
- 发布时间：2026-02-17 09:58
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8es2eu42

## 思路
我们需要求出对于每个数，序列中除了它以外的数的 LCM。

但 LCM 可能非常大，我们考虑分解质因数。对于若干个数，它们的 LCM 就是 $\Pi p_i^{mx1_{p_i}}$，其中 $mx1_{p_i}$ 表示质因子 $p_i$ 在每个数中出现的最大次数。

现在考虑去掉第 $i$ 个数产生的影响。对于 $a_i$ 的每个质因子 $j$，如果 $j$ 在 $a_i$ 中出现的次数为 $mx1_j$，则会产生影响。假设 $j$ 在所有数中出现次数的次大值 为 $mx2_j$，则我们需要在整个序列上的 LCM 上乘以 $j^{mx1_j-mx2_j}$ 的逆元。

注意这里 $mx1$ 和 $mx2$ 可能是相等的，此时没有影响。

## 实现
如果直接朴素实现会被卡常，所以我们需要先求出值域内质数再分解。

复杂度不是很会分析，但上界是 $\mathcal O(n\sqrt P \log M)$，其中 $P$ 为质因子数量，$M$ 为模数。

[赛时提交记录](https://atcoder.jp/contests/abc445/submissions/73321049)。

---

### 题解 11：题解：AT_abc445_e [ABC445E] Many LCMs

- 作者：weilycoder（UID 818693）
- 发布时间：2026-02-16 20:51
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/h8ymcjzw

略水．

---

先考虑不去掉这个数怎么做．

显然 LCM 就是每个质因子的出现次数取最大值的乘积．

现在可以去掉一个数，对于每个质因子，如果其出现次数不是最多，则对答案没有影响；否则换成其出现次数的次大值即可，这里次大值显然是非严格次大．

因此还剩下如何对每个数求各个质因子的出现次数．

这里注意到值域 $V$ 为 $10^{7}$，因此可以筛法求出每个数的最小质因子，这个筛法可以使用线性筛，因此可以做到 $\mathcal O\left(V\right)$．这样因数分解的复杂度最劣为 $\mathcal O\left(\log V\right)$．

算上求逆元，总复杂度为 $\mathcal O\left(V+N\log V\log P\right)$．精细实现一下应该可以把 $\log P$ 的因子去掉．

[Submission](https://atcoder.jp/contests/abc445/submissions/73310835).

---

### 题解 12：题解：AT_abc445_e [ABC445E] Many LCMs

- 作者：KinoHimari（UID 1280959）
- 发布时间：2026-02-16 19:07
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6ax0pnhc

# [ABC445-E](https://atcoder.jp/contests/abc445/tasks/abc445_e)

给出长为 $n$ 的正整数序列 $a$，对于每个 $1 \le i \le n$，求出 $\operatorname{lcm}_{1 \le j \le n \land j \not= i} a_i$ . 答案对 $998244353$ 取模，多测。

$1 \le T \le 10^5, 2 \le n \le 2 \times 10^5, \sum n \le 2 \times 10^5, 1 \le a_i \le 10^7$.

---

最开始时猜测可能要利用 $\operatorname{lcm}(a, b) = \frac{a \times b}{\gcd(a, b)}$ 之类的东西，但这个思路假了。

后来感觉要用质因数表达每个数，计算 $\operatorname{lcm}$ 就是每个质因子在指数上取 $\max$.

于是对于每个 $1 \le i \le n$，把所有出现过的质因子拿出来，判断它的最高次是否是 $a_i$ 唯一贡献的，如果是就需要剔除它并乘上次高次；不是的话就不用处理，$a_i$ 对于这个质因子没有任何贡献。

这个思路**几乎是正确的**，但算 $n$ 轮 $\operatorname{lcm}$ 实在太慢了，~~导致最后没能拿到 E 的分呜呜。~~

实际上只需要在最开始算一次 $\operatorname{lcm}$，对每个 $a_i$ 只需要枚举它的质因子，再同上判断即可，如果需要剔除就利用逆元。

具体实现上，用`unordered_map<int, vector<int>>` 存每个质因子的次数，然后降序排序；开 $n$ 个`unordered_map<int, int>`存每个 $a_i$ 的质因子及其次数；用`unorderd_set`存出现过的质因子。~~这很夸张，当然你也可以用别的存。~~

然后有一个 trick 利用筛法可以做到 $O(a_i + n \log a_i)$ 分解质因数。在做欧拉筛时可以顺便预处理出每个数最小的质因子 $low$，这样在分解时就不用一个个找了，直接将 $low$ 除尽，做若干轮即可。每次原数的大小至少减半，所以复杂度是 $\log$ 的。具体可以看代码。

最后记得清空多测。

---

[Submission #73340800 - AtCoder Beginner Contest 445](https://atcoder.jp/contests/abc445/submissions/73340800)

```cpp
#include<bits/stdc++.h>
#define ll long long
#define QWQ cout << "qwq\n"
#define endl cout << '\n'
#define DEBUG(xxx) cerr << #xxx << " = " << xxx << '\n'
#define pushb push_back
#define pow fast_pow
#define Clear(xxx) memset(xxx, 0, sizeof(xxx))
using namespace std;
ll read(){
	ll x = 0, f = 1;
	char ch = getchar();
	for(ch; ch < '0' || ch > '9'; ch = getchar()) if(ch == '-') f = -1;
	for(ch; ch >= '0' && ch <= '9'; ch = getchar()) x = x * 10 + ch - '0';
	return x * f;
}
constexpr int INF = 1e9, N = 2e5 + 5, A = 1e7, MOD = 998244353;
bool notp[A + 5];
vector<int> pri;
int low[A + 5], T, n, a[N];
unordered_map<int, vector<int>> ump;
unordered_map<int, int> buc[N];
unordered_set<int> ust;
int pow(int x, int k){
	int ret = 1;
	while(k){
		if(k & 1) ret = 1ll * ret * x % MOD;
		k >>= 1;
		x = 1ll * x * x % MOD;
	}
	return ret;
}
int inv(int x){
	return pow(x, MOD - 2);
}
void clear(){
	ump.clear();
	ust.clear();
	for(int i = 1; i <= n; i++) buc[i].clear();
}
int main(){
	for(int i = 2; i <= A; i++){
		if(!notp[i]) pri.pushb(i), low[i] = i;
		for(int j = 0; j < pri.size() && i * pri[j] <= A; j++){
			notp[i * pri[j]] = 1;
			low[i * pri[j]] = pri[j]; // 计算 low
			if(i % pri[j] == 0) break;
		}
	}
	T = read();
	for(int i = 1; i <= T; i++){
		clear();
		n = read();
		for(int i = 1, p; i <= n; i++){
			a[i] = p = read();
			while(p > 1){ // 分解质因数
				int k = low[p], cnt = 0;
				while(p % k == 0) cnt++, p /= k;
				buc[i][k] = cnt;
				ump[k].pushb(cnt);
				ust.insert(k);
			}
		}
		int L = 1;
		for(auto i : ust){
			sort(ump[i].begin(), ump[i].end(), greater<>());
			L = 1ll * L * pow(i, ump[i][0]) % MOD;
		}
		for(int i = 1; i <= n; i++){
			int ans = L;
			for(auto [j, cnt] : buc[i])
				if(ump[j][0] == cnt && (ump[j].size() == 1 || ump[j][1] < cnt)){
					ans = 1ll * ans * inv(pow(j, cnt)) % MOD;
					if(ump[j].size() > 1) ans = 1ll * ans * pow(j, ump[j][1]) % MOD;
				}
			cout << ans << ' ';
		}
		endl;
	}
	return 0;
}
```

---

