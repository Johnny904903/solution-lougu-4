# AT_abc488_f [ABC488F] Visible Numbers

- 难度：提高+/省选−（difficulty=5）
- 标签：容斥原理, 期望
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc488_f

## 题目描述

$ N $  枚のカードがあります。  $ i $  枚目のカードの表には整数  $ A_i $  が、裏には整数  $ B_i $  が書かれています。

高橋君は、各カードについて独立に表と裏のどちらを上にするかを等確率で決めて、 $ N $  枚のカードを全て机の上に置きます。

 $ N $  枚のカードを全て机の上に置いた後、上を向いている面に書かれた整数の種類数を  $ X $  とします。  $ X^2 $  の期待値を $ {}\bmod{998244353} $  で求めてください。

期待値 $ {}\bmod{998244353} $  の定義求める期待値は必ず有理数になることが証明できます。 また、この問題の制約のもとでは、求める有理数を既約分数  $ \frac{P}{Q} $  で表した時、 $ Q {{}\not\equiv{}} 0 \pmod{998244353} $  となることが証明できます。 よって、 $ R \times Q \equiv P \pmod{998244353}, 0 \leq R \lt 998244353 $  を満たす整数  $ R $  が一意に定まります。 この  $ R $  を答えてください。

## 输入格式

入力は以下の形式で標準入力から与えられる。

> $ N $  $ A_1 $   $ B_1 $  $ A_2 $   $ B_2 $  $ \vdots $  $ A_N $   $ B_N $

## 输出格式

答えを出力せよ。

## 样例

### 样例输入 #1

```text
3
1 3
3 2
2 3
```

### 样例输出 #1

```text
124780549
```

### 样例输入 #2

```text
10
3 1
4 1
5 9
2 6
5 3
5 8
9 7
9 3
2 3
8 4
```

### 样例输出 #2

```text
561512494
```

### 样例输入 #3

```text
15
10 14
9 9
1 2
9 12
10 1
6 13
5 9
12 2
11 12
1 8
6 12
1 11
11 8
12 13
12 6
```

### 样例输出 #3

```text
762331213
```

## 提示

### Sample Explanation 1

$ 1,2,3 $  枚目のカードの上面に書かれた数の組は  $ (1,3,2),(1,3,3),(1,2,2),(1,2,3),(3,3,2),(3,3,3),(3,2,2),(3,2,3) $  が等確率で現れます。 それぞれの場合で  $ X $  の値は  $ 3,2,2,3,2,1,2,2 $  であり、 $ X^2 $  の期待値は  $ \frac{39}{8} $  です。

### Constraints

- $ 1 \leq N \leq 2 \times 10^5 $
- $ 1 \leq A_i \leq 2N $
- $ 1 \leq B_i \leq 2N $
- 入力は全て整数

## 题解（共 17 篇，已抓取 17 篇）

### 题解 1：题解：AT_abc488_f [ABC488F] Visible Numbers

- 作者：majingxuan123（UID 1191031）
- 发布时间：2026-12-13 15:35
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/vk3r6k5q

赛时不知道在想些什么，读错了题，对着滚木组合思考，F 没了。

---

看见期望直接拆贡献，再根据线性性接着拆。

设 $I_c$ 表示颜色 $c$ 是否出现。

因为 $X=\sum\limits_c I_c$，所以有 $X^2=(\sum\limits_c I_c)^2=\sum\limits_c I_c^2+2\sum\limits_c\sum\limits_{c'<c} I_cI_{c'}$。

因为 $I_c\in\{0,1\}$，所以 $I_c^2=I_c$，于是根据线性性，$E(X^2)=\sum\limits_c E(I_c)+2\sum\limits_c\sum\limits_{c'<c} E(I_cI_{c'})$。

$E(I_c)$ 怎么求？

- 有 $(c,c)$ 的卡牌，$E(I_c)=1$。
- 否则，需要至少有一个 $c$ 的卡牌正面为 $c$，设其数量为 $cnt$，容斥一下，则 $E(I_c)=1-2^{-cnt}$。

$E(I_cI_{c'})$ 怎么求？

- 没有 $(c,c')$ 的卡牌，则它们互不影响，$E(I_cI_{c'})=E(I_c)E(I_{c'})$。
- 否则，还是容斥，因为不可能存在同时没有 $c,c'$ 的情况，$E(I_cI_{c'})=1-(1-E(I_c))-(1-I_{c'})=E(I_c)+E(I_{c'})-1$。

实现的话直接先算出每个 $E(I_c)$ 并计入答案，把 $(sum-E(I_c))E(I_c)$ 计入答案，最后枚举卡牌，把特殊的点对重新计算贡献即可。

:::info[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=4e5+10,P=998244353;
int n,a[N],p[N];
int cnt[N][2];
int power(int a,int b){
	int res=1;
	while(b){
		if(b&1)res=1LL*res*a%P;
		a=1LL*a*a%P;
		b>>=1;
	}
	return res;
}
map<pair<int,int>,int> mp; 
int x[N],y[N];
int main(){
	cin>>n;
	p[0]=1;
	for(int i=1;i<=n;i++){
		cin>>x[i]>>y[i];
		if(x[i]>y[i])swap(x[i],y[i]);
		if(x[i]==y[i])cnt[x[i]][0]++;
		else cnt[x[i]][1]++,cnt[y[i]][1]++,mp[make_pair(x[i],y[i])]++;
		p[i]=p[i-1]*2%P;
	}
	int sum=0,res=0,temp=power(p[n],P-2);
	for(int i=1;i<=n<<1;i++)
		a[i]=(cnt[i][0]?1:1LL*(p[cnt[i][1]]-1)*p[n-cnt[i][1]]%P*temp%P),sum=(sum+a[i])%P;
	for(int i=1;i<=n<<1;i++)
		res=(res+1LL*(sum-a[i])*a[i]%P)%P;
	for(int i=1;i<=n;i++){
		int &t=mp[make_pair(x[i],y[i])];
		if(!t)continue;
		res=(res-2LL*a[x[i]]*a[y[i]]%P+P)%P; 
		res=(res+2LL*(a[x[i]]+a[y[i]]-1)%P+P)%P;
		t=0; 
	}
	cout<<(sum+res)%P<<'\n';
	return 0;
}
```
:::

---

### 题解 2：题解：AT_abc488_f [ABC488F] Visible Numbers

- 作者：2huk（UID 748509）
- 发布时间：2026-12-14 08:44
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/1xx7d02r

平方的期望，拆贡献。

$$
E(x^2) = E\left(\sum_{i=1}^{2n}\sum_{j=1}^{2n}[i出现][j出现]\right)
$$

因此我们只需要对每一对 $(i,j)$，算出这两种颜色同时出现的概率 $P_{i,j}$，那么 $\sum P_{i,j}$ 就是答案。

- 如果 $i=j$：即 $i$ 出现的概率。如果存在 $A_k=B_k=i$ 则概率为 $1$。否则预处理 $i$ 出现过几次，则概率为 $1 - \frac 1{2^{cnt_i}}$。设 $i$ 出现的概率为 $P_i$。
- 否则，如果存在 $k$ 使得 $A_k=i,B_k=j$ 或 $A_k=j,B_k=i$：
  - 如果存在 $A_l=B_l=i$，则答案为 $P_j$；
  - 如果存在 $A_l=B_l=j$，则答案为 $P_i$；
  - 否则，先统计这样的 $k$ 的数量 $cnt_{i,j}$。答案为：
    $$\left(1-\frac 2{2^{cnt_{i,j}}}\right) + \frac 1{2^{cnt_{i,j}}}\left(1-\frac 1{2^{cnt_i-cnt_{i,j}}}\right)+ \frac 1{2^{cnt_{i,j}}}\left(1-\frac 1{2^{cnt_j-cnt_{i,j}}}\right)$$
- 否则，$i,j$ 的出现与否是独立的，答案为 $P_iP_j$。

注意到前两种 $(i,j)$ 只有 $\mathcal O(n)$ 对，直接计算即可。第三种计算时，先枚举 $i$，然后从总和中扣去与 $i$ 有连边的 $j$。总复杂度 $\mathcal O(n)$。

:::success[Code]
```cpp
#include <bits/stdc++.h>

using namespace std;

#define int long long

const int N = 1e6 + 10, P = 998244353;

int n, a[N], b[N], res, both[N], cnt[N], pw[N], inv[N], p[N];
map<pair<int, int>, int> mp;
map<int, int> g[N];

signed main() {
	pw[0] = 1;
	for (int i = 1; i < N; ++ i ) pw[i] = 2 * pw[i - 1] % P;
	inv[0] = 1;
	for (int i = 1; i < N; ++ i ) inv[i] = 1ll * inv[i - 1] * 
		((P + 1) >> 1) % P;
	
	cin >> n;
	for (int i = 1; i <= n; ++ i ) {
		cin >> a[i] >> b[i];
		if (a[i] > b[i]) swap(a[i], b[i]);
		if (a[i] != b[i]) mp[{a[i], b[i]}] ++ ;
		if (a[i] == b[i]) both[a[i]] ++ ;
		cnt[a[i]] ++, cnt[b[i]] ++ ;
		g[a[i]][b[i]] = 1;
		g[b[i]][a[i]] = 1;
	}
	
	for (int i = 1; i <= 2 * n; ++ i ) {
		if (both[i]) p[i] = 1;
		else {
			int t = inv[cnt[i]];
			p[i] = (1 - t + P) % P;
		}
		res = (res + p[i]) % P;
	}
	
	for (auto [e, c] : mp) {
		auto [i, j] = e;
		int t;
		if (both[i] && both[j]) t = 1;
		else if (both[i]) t = p[j];
		else if (both[j]) t = p[i];
		else t = (1 + 1ll * inv[c] * (-inv[cnt[i]-c] - inv[cnt[j]-c])) % P;
		if (t < 0) t += P;
		res = (res + 2ll * t) % P;
	}
	int tot = 0;
	for (int i = 1; i <= 2 * n; ++ i ) {
		tot = (tot + p[i]) % P;
	}
	for (int i = 1; i <= 2 * n; ++ i ) {
		int t = 0;
		for (auto [j, _] : g[i])
			if (i != j) {
				t = (t + p[j]) % P;
			}
		t = (1ll * tot - t - p[i]) % P;
		if (t < 0) t += P;
		res = (res + 1ll * t * p[i]) % P;
	}
	cout << res;
	return 0;
}
```

---

### 题解 3：题解：AT_abc488_f [ABC488F] Visible Numbers

- 作者：_zyx2012（UID 1934210）
- 发布时间：2026-12-13 11:05
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/61m0ivef

题意简述：你有 $N$ 张牌，第 $i$ 张牌正面为 $A_i$ 背面为 $B_i$，把它们放在桌子上，随机选择每张牌是否翻面，问不同数字个数的平方的期望。

先考虑如果我们已经确定了顺序，该怎么去算它。

我们显然可以计算多少种不同的数字出现过，再平方，但是这样难以推广到期望。

那么，我们去考虑一对 $1 \leq i,j \leq N$ 的贡献，显然，如果 $i$ 和 $j$ 都出现过，它会对答案产生 $1$ 的贡献，否则产生 $0$ 的贡献。

那么，记 $\operatorname{P}(i,j)$ 为 $i$ 和 $j$ 都出现过的概率，答案为：

$$
\sum\limits_{i=1}^{2 \times N} \sum\limits_{j=1}^{2 \times N} \operatorname{P}(i,j)
$$

这个东西不是很好算，记 $\operatorname{P'}(i)$ 为 $i$ 每出现过的概率，$\operatorname{P'}(i,j)$ 为 $i,j$ 都没出现过的概率，则上式等价于：

$$
\sum\limits_{i=1}^{2 \times N} \sum\limits_{j=1}^{2 \times N} 1-\operatorname{P'}(i)-\operatorname{P'}(j)+\operatorname{P'}(i,j)
$$

拆一下：

$$
(2 \times N)^2-4 \times N \times \sum\limits_{i=1}^{2 \times N} \operatorname{P'}(i)+\sum\limits_{i=1}^{2 \times N} \sum\limits_{j=1}^{2 \times N} \operatorname{P'}(i,j)
$$

第一、二部分很好算，但是这个第三部分怎么搞。

注意到如果 $i$ 和 $j$ 没有在同一张牌中出现过且 $i \neq j$，那么 $\operatorname{P'}(i,j)=\operatorname{P'}(i) \times \operatorname{P'}(j)$，而在同一张牌中出现过的对至多 $\mathcal{O}(n)$ 对，而且这中情况显然有 $\operatorname{P'}(i,j)=0$。

那就先不管出没出现过一律按照 $\operatorname{P'}(i,j)=\operatorname{P'}(i) \times \operatorname{P'}(j)$ 算，然后再把 $i,j$ 在同一张牌中出现过的情况减掉。

$i=j$ 的情况显然有 $\operatorname{P'}(i,j)=\operatorname{P'}(i)$，减掉 $\operatorname{P'}(i)^2$，加上 $\operatorname{P'}(i)$，然后这道题就做完啦！

令 $S=\{(A_i,B_i)\} \cup \{(A_i,B_i)\}$，最终答案：

$$
(2 \times N)^2-4 \times N \times \sum\limits_{i=1}^{2 \times N} \operatorname{P'}(i)+\left(\sum\limits_{i=1}^{2 \times N} \operatorname{P'}(i)\right)^2-\sum\limits_{(i,j) \in S} P'(i)P'(j)+\sum\limits_{i=1}^{2 \times N} P'(i)-P'(i)^2
$$

:::info[Code]
```cpp
#include <bits/stdc++.h>
using namespace std;

using i64 = long long;
using u64 = unsigned long long;
using u32 = unsigned;

using i128 = __int128;
using u128 = unsigned __int128;

mt19937_64 mrand((u64)random_device{}() << 32 ^ random_device{}() ^
	chrono::high_resolution_clock::now().time_since_epoch().count());
template<class T = i64,class T2>T rnd(T l,T2 r){
return uniform_int_distribution<T>(l,r)(mrand);}

constexpr int mod = 998244353;

inline int fpow(int x,int y){
    int ret = 1,pw = x;
    for (;y;y >>= 1){
        if (y & 1) ret = ret * 1LL * pw % mod;
        pw = pw * 1LL * pw % mod;
    }
    return ret;
}
inline int qinv(int x){return fpow(x,mod - 2);}

int main (){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);

	int n;
	cin >> n;

	vector<int> a(n + 1),b(n + 1),cnt(n << 1 | 1),c(n + 1);

	for (int i = 1;i <= n;i++){
		cin >> a[i] >> b[i];
		c[i] = i;
		if (a[i] > b[i]) swap(a[i],b[i]);
		if (a[i] != b[i]) cnt[a[i]]++,cnt[b[i]]++;
		else cnt[a[i]] = n + 1;
	}

	n <<= 1;
	i64 ans = n * 1LL * n,cnt1 = 0;
	vector<int> napr(n + 1);

	for (int i = 1;i <= n;i++){
		if (cnt[i] <= n >> 1) napr[i] = fpow(2,mod - 1 - cnt[i]);
		else napr[i] = 0;
		cnt1 += napr[i];
	}

	cnt1 %= mod;
	ans = (ans - cnt1 * n * 2 + cnt1 * cnt1) % mod;

	sort(c.begin() + 1,c.end(),[&](int x,int y){
		if (a[x] != a[y]) return a[x] < a[y];
		return b[x] < b[y];
	});

	vector<int> vis(n + 1);

	for (int i = 1;i <= n >> 1;i++) if (a[c[i]] != a[c[i - 1]]||b[c[i]] != b[c[i - 1]])
		(ans -= napr[a[c[i]]] * 2LL * napr[b[c[i]]]) %= mod;

	for (int i = 1;i <= n;i++) if (!vis[i])
		(ans -= napr[i] * 1LL * napr[i]) %= mod,
		(ans += napr[i]) %= mod;

	cout << (ans + mod) % mod << '\n';
}
```
:::

---

### 题解 4：题解：AT_abc488_f [ABC488F] Visible Numbers

- 作者：Judging_zhu（UID 784175）
- 发布时间：2026-12-13 09:31
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/tyef6yne

为纪念第一次这么靠前，我写了 100 min 的题解。

怎么公式不让写中文啊。
### Part 1.
首先把 $X^2$ 拆开。

令 $I_v$ 表示数字 $v$ 是否出现在朝上的一面：

$$ I_v= \begin{cases} 1,& v\text{  appears at least once as }\ 0,& v\text{ none appear} \end{cases} $$

因为：

$$ X=\sum_{v=1}^{M} I_v$$

其中 $ M=2N $，所以：

$$ X^2 =\left(\sum_v I_v\right)^2 =\sum_v I_v+2\sum_{u<v}I_uI_v $$

取期望：

$$ E[X^2] =\sum_v P(I_v=1) +2\sum_{u<v}P(I_u=1,I_v=1) $$

于是问题变成：

- 每个数字 $v$ 出现的概率；
- 每对数字 $u,v$ 同时出现的概率。

### Part 2.

然后我们来求单点有多大的概率出现。

把每张牌看成一边：
- 如果 $A_i$ 不等于 $B_i$，连他俩的边。
- 若相同，即自环。

我们设 $d_v$ 为包含数字 $v$ 的牌的数量（自环只算一次），$lp_v$ 是否存在一张牌两面都是 $v$。

若存在自环，那么无论怎么翻都一定出现。否则该数字不出现，当且仅当所有包含 $v$ 的牌都选了另一面。每张牌独立选择，所以概率是：
$$
q_v=2^{-d_v}
$$
定义：
$$
a_v=P(v\text{ do not appear})
$$
则：
$$
a_v= \begin{cases} 0,&lp_v=1\ q_v,&lp_v=0 \end{cases}
$$
因此：
$$
P(I_v=1)=1-a_v
$$
所以：
$$
 \sum_v P(I_v=1) =\sum_v(1-a_v) =M-\sum_v a_v
$$

### Part 3.
对于 $u < v$，显然：
$$
P(u,v\text{ all appeared
}) =1-P(u\text{ do not appear
})-P(v\text{ do not appear
}) +P(u,v\text{ none appear
})
$$
即：
$$
P(I_u=1,I_v=1) =1-a_u-a_v+b_{uv}
$$
其中：
$$
b_{uv}=P(u\text{ and }v\text{ none appear})
$$
来分析一下 $b_{uv}$：

1. $u$ 或 $v$ 自环，必出现，为 $0$。
2. 存在 $(u,v)$，同选，亦为 $0$。
3. 其他情况，为了让 $u$ 不出现，所有包含 $u$ 的牌都必须选择另一面，共有 $d_u$
  张牌被强制选择，$v$ 同理，故为 $2^{-(d_u+d_v)}=q_uq_v$。

### Part 4.

那么如何快速计算所有 $b_{uv}$ 的和呢（后文用 $B$ 代替）？

我们设所有非自环数字构成集合 $S$。

如果无 $(u,v)$，那么：
$$
 \sum_{u<v}q_uq_v =\frac{\left(\sum_{v\in S}q_v\right)^2-\sum_{v\in S}q_v^2}{2} 
$$
我们可以令 $s_1=sum q_v,s_2=sum q_v^2$。

即其贡献（非自环点对）为 $pa=\frac{s_1^2-s_2}{2}$。

但是有些点对之间存在至少一张牌 $(u,v)$，这些点对的 $=0$，需减去。

还有要注意如果有多张相同的牌 $(u,v)$，只需要减去一次，因为 $b_{uv}$ 只关心是否存在边，不关心边的数量。

所以需要把所有非自环的无向边 $(\min(u,v),\max(u,v))$ 排一下，然后去重，每对减去一次 $\sum_{\text{different }(u,v)}q_uq_v$。

### Part 5.
令 $sa=\sum_v a_v$。

总点对数为 $\binom{M}{2}=\frac{M(M-1)}2$。

所有点对之和为 $(M-1)\sum_v a_v=(M-1)sa$。

所以所有点对同时出现的概率之和 $ sum_e=\binom{M}{2}-(M-1)sa+B $。

得：
$$
E[X^2] =(M-sa)+2\cdot sum_e
$$

完结，撒哈！

---

### 题解 5：题解：AT_abc488_f [ABC488F] Visible Numbers

- 作者：chen_yu_hang（UID 1038127）
- 发布时间：2026-12-16 15:05
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/bu22l00a

不错的期望题，可惜脑抽了去看 G 回来时 5min 想到正解然后结束了。

考虑组合意义，就是任选两种数字（可以相同），两种数字同时存在的方案数之和。

先除个 $2^n$ 变成求方案数，将每种数字分为两类，存在一张卡片两面都是该数的和没有的。显然前者一定存在，称为存在数。

枚举数字 $i$，设数字 $x$ 共在 $cnt_x$ 张牌上出现（不计两面同数字的），$num$ 为存在数个数，$sum$ 为每个非存在数的 $2^{n-cnt_x}(2^{cnt_x}-1)$ 之和。

- 当 $i$ 是存在数时，答案加每个数存在的方案数之和即可：
  $$num2^n+sum$$
- 当 $i$ 不是存在数时，和存在数的方案数是好算的。
  $$2^{n-cnt_i}(2^{cnt_i}-1)num$$
  不存在数考虑是否和 $i$ 共用过一张牌，由于一共 $n$ 张牌，所以共用过的数之和不超过 $2n$。没共用过的数的方案数之和用总方案数减去共用过的即可。再把有 $i$ 的牌的方案数单独算一下就行。设 $gs_x$ 为在有 $i$ 的牌中 $x$ 出现次数，则方案数为：
  $$(sum-\sum_x 2^{n-cnt_x}(2^{cnt_x}-1))\frac{2^{cnt_i}-1}{2^{cnt_i}}$$
  共用过的考虑每一个数，用总方案数减去不合法的方案数，即可：
  $$\sum_x2^n-2^{n-cnt_i}-2^{n-cnt_x}$$
最后答案除以 $2^n$ 即可，时间复杂度 $O(n)$。

由于我比较懒，所以写了个 $O(n\log_2n)$ 的。

:::success[$\texttt{code}$]
```cpp
#pragma GCC optimize("Ofast","inline")
#include<bits/stdc++.h>
#define ll long long
using namespace std;
const ll N=4e5+10,mod=998244353;
vector<ll> e[N];
ll p2[N],a[N],b[N],cnt[N],gs[N];
bool hv[N];
ll n,num,ans; 
ll power(ll x,ll y)
{
	ll z=1;
	while(y)
	{
		if(y&1) z=x*z%mod;
		x=x*x%mod,y>>=1;
	}
	return z;
}
void p2_init()
{
	p2[0]=1;
	for(int i=1;i<=2*n;i++) p2[i]=(p2[i-1]<<1)%mod;
}
ll f(ll x)
{
	return p2[n-x]*(p2[x]-1)%mod; 
}
int main()
{
	ios::sync_with_stdio(0);
	cin.tie(0); cout.tie(0);
	cin>>n; p2_init();
	for(int i=1;i<=n;i++) cin>>a[i]>>b[i];
	for(int i=1;i<=n;i++)
	{
		if(a[i]==b[i]) num+=!hv[a[i]],hv[a[i]]=1;
		else cnt[a[i]]++,cnt[b[i]]++;
		e[a[i]].push_back(i);
		e[b[i]].push_back(i); 
	}
	ll sum=0;
	for(int i=1;i<=2*n;i++) 
		if(!hv[i]) sum=(sum+f(cnt[i]))%mod;
	for(int i=1;i<=2*n;i++)
	{
		vector<ll> V;
		for(auto v:e[i])
		{
			if(!gs[a[v]]&&!hv[a[v]]) V.push_back(a[v]);
			if(!gs[b[v]]&&!hv[b[v]]) V.push_back(b[v]);
			gs[a[v]]++,gs[b[v]]++;
		}
		ll ss=sum;
		if(hv[i]) ans=(ans+num*p2[n]+ss)%mod;
		else
		{
			ans=(ans+f(cnt[i])*num)%mod;
			for(auto v:V)
			{
				ss=(ss-f(cnt[v])+mod)%mod;
				if(v==i) ans=(ans+f(cnt[v]))%mod;
				else ans=(ans+p2[n]-p2[n-cnt[i]]-p2[n-cnt[v]]+2*mod)%mod;
			}
			ans=(ans+ss-ss*power(p2[cnt[i]],mod-2)%mod+mod)%mod;
		}
		for(auto v:e[i]) gs[a[v]]--,gs[b[v]]--;
	}
	cout<<ans*power(p2[n],mod-2)%mod;
	return 0;
}
```
:::

---

### 题解 6：题解：AT_abc488_f [ABC488F] Visible Numbers

- 作者：yangshengyue（UID 1720478）
- 发布时间：2026-12-14 16:47
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/hvlyvuye

## 题意简述

有 $N$ 张卡片，第 $i$ 张卡片正面写 $A_i$，背面写 $B_i$。每张卡片独立地以 $\frac12$ 的概率选择一面朝上。设 $X$ 为所有朝上的面中不同整数的个数，求 $E[X^2] \bmod 998244353$。

---

## 思路分析

### 期望的线性性

令指示变量

$$
I_v = \begin{cases}
1, & \text{数字 } v \text{ 至少出现在某张朝上的卡片上},\\
0, & \text{否则}.
\end{cases}
$$

则 $X = \sum_{v=1}^{2N} I_v$，于是

$$
X^2 = \sum_{v=1}^{2N} I_v^2 + \sum_{u \ne v} I_u I_v.
$$

因为 $I_v \in \{0,1\}$，所以 $I_v^2 = I_v$，从而

$$
E[X^2] = \sum_{v=1}^{2N} E[I_v] + 2\sum_{u<v} E[I_u I_v].
\tag{1}
$$

因此只需要分别求出 $p_v = E[I_v]$ 和 $E[I_u I_v]$。

---

### 单个数字出现的概率

把每个数字 $v$ 看作图上的一个点，每张卡片 $(A_i,B_i)$ 看作一条无向边，重边和自环都保留。

设 $c_v$ 为包含数字 $v$ 的卡片数量，重边按出现次数累计。

- 如果存在一张卡片满足 $A_i = B_i = v$，那么无论这张卡片哪面朝上，$v$ 都一定出现，因此 $p_v = 1$。
- 否则，每张包含 $v$ 的卡片都有 $\frac12$ 的概率不显示 $v$，且各卡片独立，所以 $v$ 完全不出现的概率是 $(\frac12)^{c_v}$，从而

$$
p_v = 1 - \left(\frac12\right)^{c_v}.
$$

---

### 两个数字同时出现的概率

考虑 $u \ne v$，分两种情况。

**情况一：不存在卡片同时包含 $u$ 和 $v$。**

此时涉及 $u$ 的卡片集合与涉及 $v$ 的卡片集合不相交，事件 $\{I_u=1\}$ 与 $\{I_v=1\}$ 独立，因此

$$
E[I_u I_v] = p_u p_v.
$$

**情况二：存在卡片同时包含 $u$ 和 $v$。**

这张卡片无论哪面朝上，$u$ 和 $v$ 中至少有一个会出现，因此“$u$ 和 $v$ 都不出现”的概率为 $0$。由容斥原理，

$$
P(I_u=1,I_v=1) = 1 - P(I_u=0) - P(I_v=0).
$$

又 $P(I_u=0)=1-p_u$，$P(I_v=0)=1-p_v$，所以

$$
E[I_u I_v] = p_u + p_v - 1.
\tag{2}
$$

---

### 计算答案

先假设所有数字对都独立，则

$$
\sum_{u \ne v} p_u p_v
= \left(\sum_v p_v\right)^2 - \sum_v p_v^2.
$$

代入式 $(1)$，得到初始值

$$
S = \left(\sum_v p_v\right)^2 - \sum_v p_v^2 + \sum_v p_v.
$$

但是，对于每一条**不同的**无向边 $(u,v)$（即存在至少一张卡片同时包含 $u$ 和 $v$），上式中的贡献是 $2p_up_v$，而实际贡献应为

$$
2(p_u + p_v - 1).
$$

因此需要对每条不同的无向边 $(u,v)$ 做修正：

$$
2\big[(p_u + p_v - 1) - p_u p_v\big]
= 2\big[1 - (1-p_u)(1-p_v)\big].
$$

最终答案为

$$
E[X^2]
= \sum_v p_v + 2\sum_{u<v} E[I_u I_v].
\tag{3}
$$

其中 $E[I_u I_v]$ 按上述两种情况计算。

---

### 复杂度

将卡片去重后需要枚举所有不同的无向边。去重可以用排序实现，也可以用哈希表实现。

- 时间复杂度：$O(N \log N)$（排序去重）或 $O(N)$（哈希表，期望）。
- 空间复杂度：$O(N)$。

---

## 代码实现

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const int MOD=998244353;
const int N=4e5+10;
ll ip[N];
int c[N],sm[N];
pair<int,int> e[N];

ll pw(ll a,ll b){
    ll r=1;
    for(;b;b>>=1,a=a*a%MOD)
        if(b&1)r=r*a%MOD;
    return r;
}

int main(){
    ios::sync_with_stdio(false);cin.tie(0);
    int n;cin>>n;
    ll inv2=pw(2,MOD-2);
    ip[0]=1;
    for(int i=1;i<=2*n;i++)ip[i]=ip[i-1]*inv2%MOD;
    int m=0;
    for(int i=0;i<n;i++){
        int a,b;cin>>a>>b;
        if(a==b)sm[a]++;
        else{
            c[a]++,c[b]++;
            if(a>b)swap(a,b);
            e[m++]={a,b};
        }
    }
    sort(e,e+m);
    m=unique(e,e+m)-e;
    vector<ll> p(2*n+2),q(2*n+2);
    ll sp=0,sp2=0;
    for(int v=1;v<=2*n;v++){
        if(sm[v])q[v]=0,p[v]=1;
        else q[v]=ip[c[v]],p[v]=(1-q[v]+MOD)%MOD;
        sp=(sp+p[v])%MOD;
        sp2=(sp2+p[v]*p[v]%MOD)%MOD;
    }
    ll st=(sp*sp%MOD-sp2+MOD)%MOD;
    st=st*inv2%MOD;
    for(int i=0;i<m;i++){
        int u=e[i].first,v=e[i].second;
        ll puv=(1-q[u]-q[v]+2*MOD)%MOD;
        ll old=p[u]*p[v]%MOD;
        st=(st+(puv-old+MOD)%MOD)%MOD;
    }
    ll ans=(sp+2*st%MOD)%MOD;
    cout<<ans<<'\n';
    return 0;
}
```

---

本文在写作完成后使用 DeepSeek 进行了润色。

---

### 题解 7：题解：AT_abc488_f [ABC488F] Visible Numbers

- 作者：__biu_biu_biu__（UID 1238483）
- 发布时间：2026-12-14 17:22
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/wstbu4vo

题目要你去求 $\mathbb{E}{(X^2)}$，$X$ 为 $n$ 张卡牌正面不同数字的数量。

考虑经典 trick，拆成每个数字出现的次数相加，即 $\mathbb{E}{(X^2)}=\mathbb{E}{((\sum x_i)^2)}$，进一步化简：
$$\mathbb{E}{(\sum x_i^2+\sum\limits_{i\not =j} x_ix_j)}=\sum\mathbb{E}{(x_i^2)}+\sum\limits_{i\not =j}\mathbb{E}{(x_ix_j)}$$
我们定义的 $x_i$ 表示 $i$ 这个数字是否出现过，因此 $x_i\in \{0,1\}$，观察一下得到 $x_i^2=x_i$，则只需要求 $\sum \mathbb{E}{(x_i)}+\sum\limits_{i\not =j}\mathbb{E}{(x_ix_j)}$。

先考虑 $\mathbb{E}{(x_i)}$ 的求法，如果任意一张卡牌的两面 $a_i=b_i=i$，则 $i$ 一定会出现，期望为 $1$。否则如果有 $c_i$ 张卡牌出现过 $i$，则期望为 $1-2^{-c_i}$。

再考虑 $\mathbb{E}{(x_ix_j)}$，考虑分为两种情况讨论：
- $i,j$ 不存在在同一张卡牌上，则 $i,j$ 是独立的，$\mathbb{E}{(x_ix_j)}=\mathbb{E}{(x_i)}\mathbb{E}{(x_j)}$。
- $i,j$ 在同一张卡牌上。我们充分发挥人类智慧，考虑以下式子：$\mathbb{E}{((1-x_i)(1-x_j))}=1-\mathbb{E}{(x_i)}-\mathbb{E}{(x_j)}+\mathbb{E}{(x_ix_j)}$，即 $\mathbb{E}{(x_ix_j)}=\mathbb{E}{((1-x_i)(1-x_j))}+\mathbb{E}{(x_i)}+\mathbb{E}{(x_j)}-1$。注意到 $\mathbb{E}{((1-x_i)(1-x_j))}$ 的组合意义是 $i,j$ 都不存在，那么由于 $i,j$ 在同一张卡牌上，则 $i,j$ 必有一个存在，因此 $\mathbb{E}{((1-x_i)(1-x_j))}=0$，故 $\mathbb{E}{(x_ix_j)}=1-\mathbb{E}{(x_i)}-\mathbb{E}{(x_j)}$。

分别处理两种情况即可，时间复杂度 $O(n)$。

:::info[代码]
```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 1e6 + 5;
const int mod = 998244353;
#define int long long
int n, a[N], b[N], p[2 * N], c[2 * N], ans, sum;
map <int,int> mp[N];
int qpow(int x, int y) {
    int ans = 1;
    while(y) {
        if(y & 1) (ans *= x) %= mod;
        (x *= x) %= mod;
        y >>= 1;
    }
    return ans;
}
signed main() {
    cin >> n;
    for(int i = 1; i <= n; i++) cin >> a[i] >> b[i], c[a[i]]++, c[b[i]]++, p[a[i]] |= (a[i] == b[i]);
    for(int i = 1; i <= 2 * n; i++) {
        if(!p[i]) p[i] = (1 - qpow(qpow(2, c[i]), mod - 2) % mod + mod) % mod;
        (sum += p[i]) %= mod;
    }
    for(int i = 1; i <= 2 * n; i++) (ans += p[i] * (1 - p[i] % mod + sum % mod + mod) % mod) %= mod;
    for(int i = 1; i <= n; i++) if(!mp[a[i]][b[i]] && a[i] != b[i]) mp[a[i]][b[i]] = mp[b[i]][a[i]] = 1, ((ans -= (2 * (1 - p[a[i]] % mod - p[b[i]] % mod + p[a[i]] * p[b[i]] % mod + 4ll * mod) % mod + mod) % mod) += mod) %= mod;
    cout << (ans + mod) % mod;
}

```
:::

---

### 题解 8：题解：AT_abc488_f [ABC488F] Visible Numbers

- 作者：BGM114514（UID 705058）
- 发布时间：2026-12-13 20:10
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/mr3kwt1k

好题啊！场上没做出来，写篇题解加深印象。

## 题意

有 $n$ 张卡片，第 $i$ 张的正反面分别写着 $A_i,B_i$，其中 $1\le A_i,B_i\le 2n$。

随机决定每张卡片的正面朝向，即每张卡片各有 $\frac{1}{2}$ 的概率正面朝上或反面朝上。

设所有卡片朝上那面组成的集合为 $S$，求 $\mathbb E(|S|^2)$ 在模 $998\,244\,353$ 意义下的值。

## 思路

期望有一个重要的性质：线性性。

这个性质适用边界有点模糊，可以简单地理解为两条：

- $\mathbb E(\sum_{i=1}^n x_i)=\sum_{i=1}^n\mathbb E(x_i)$，其中 $x_i$ 是统计对象，可以是指示函数，变量的值等等。
- $\mathbb E(kx)=k\mathbb E(x)$，其中 $x$ 是统计对象，**$k$ 必须是常数**。

在本题中的体现，就是如下式子（同时，这也是本题的核心步骤）：

$$\mathbb E(|S|^2)=\mathbb E((\sum_{i=1}^{2n}[i\in S])^2)\\

=\mathbb E(\sum_{i=1}^{2n}[i\in S]^2+2\sum_{1\le i<j\le 2n}[i\in S][j\in S])\\

=\sum_{i=1}^{2n}\mathbb E([i\in S]^2)+2\sum_{1\le i<j\le 2n}\mathbb E([i\in S][j\in S])\\

=\sum_{i=1}^{2n}\mathbb E([i\in S])+2\sum_{1\le i<j\le 2n}\mathbb E([i\in S\land j\in S])\\

=\sum_{i=1}^{2n}\mathbb P(i\in S)+2\sum_{1\le i<j\le 2n}\mathbb P(i\in S\land j\in S)$$

这里解释一下，$[\cdot]$ 是艾弗森括号，功能等价于指示函数，当括号中的事件为真时 $=1$，否则 $=0$。

第四步利用了艾弗森括号的性质，即任意次方等于自身，相乘就是把条件做逻辑与。

此时我们发现 $\mathbb P(x\in S)$ 容易计算（其中 $1\le x\le 2n$），只要令 $\mathbb P(x\notin S)$ 的初值为 $1$，对于每张卡片 $(A_i,B_i)$：

- 若 $A_i\neq B_i$，令 $\mathbb P(A_i\notin S)\leftarrow \frac{1}{2}\mathbb P(A_i\notin S),\mathbb P(B_i\notin S)\leftarrow \frac{1}{2}\mathbb P(B_i\notin S)$。
- 若 $A_i=B_i$，令 $\mathbb P(A_i\notin S)=0$。

最后 $1-P(x\notin S)$ 就是 $\mathbb P(x\in S)$。

考虑 $\mathbb P(x\in S\land y\in S)$ 如何计算（$x<y$）。

容易发现分两类情况。

- 不存在卡片 $i(1\le i\le n)$ 使得 $\min(A_i,B_i)=x\land \max(A_i,B_i)=y$。这是简单的情况，此时 $\mathbb P(x\in S\land y\in S)=\mathbb P(x\in S)\mathbb P(y\in S)$。
- 存在上述卡片。这是是本题最妙的一步，此时有如下等式：$\mathbb E([x\notin S\land y\notin S])=0$。

  考虑对 $\mathbb E([x\notin S\land y\notin S])=0$ 做变形：

  $$\mathbb E([x\notin S\land y\notin S])=0$$

  $$\mathbb E((1-[x\in S])(1-[y\in S]))=0$$

  $$\mathbb E(1-[x\in S]-[y\in S]+[x\in S][y\in S])=0$$

  $$\mathbb E(1)-\mathbb E([x\in S])-\mathbb E([y\in S])+\mathbb E([x\in S\land y\in S])=0$$

  $$1-\mathbb P(x\in S)-\mathbb P(y\in S)+\mathbb P(x\in S\land y\in S)=0$$

  $$\boxed{\mathbb P(x\in S\land y\in S)=\mathbb P(x\in S)+\mathbb P(y\in S)-1}$$

综上所述，我们找到了快速计算 $\mathbb P(x\in S\land y\in S)$ 的方法。

## 实现

实现时，可以先算出默认所有 $x\in S$ 互相独立的答案 $ans=(\sum_{i=1}^{2n}\mathbb P(i\in S))^2=\sum_{i=1}^{2n}\mathbb P(i\in S)^{\color{red}2}+2\sum_{1\le i<j\le 2n}\color{red}\mathbb P(i\in S)\mathbb P(j\in S)$。

此时 $ans$ 有两处待修正，已经用红色标出。

第一个错误就是多了个平方，这个容易修正，遍历所有 $\mathbb P(i\in S)$ 逐项修正就可以了。

接着遍历**去重后**的卡片 $(A_i,B_i)$，令 $ans\leftarrow ans-2\mathbb P(A_i\in S)\mathbb P(B_i\in S)+2(\mathbb P(A_i\in S)+\mathbb P(B_i\in S)-1)$ 即可。

## Code

讲了这么多，代码却出奇地短。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=2e5+5,inf=1e9,mod=998244353,inv2=(mod+1)/2;
int n,a[N],b[N];
set<pair<int,int> > st;
int p[N<<1];
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	cin>>n;fill(p+1,p+2*n+1,1);
	for(int i=1;i<=n;i++){
		cin>>a[i]>>b[i];
		if(a[i]==b[i])p[a[i]]=0;
		else{
			st.insert({min(a[i],b[i]),max(a[i],b[i])});
			p[a[i]]*=inv2;p[a[i]]%=mod;
			p[b[i]]*=inv2;p[b[i]]%=mod;
		}
	}
	int ans=0;
	for(int i=1;i<=2*n;i++)p[i]=(mod+1-p[i])%mod,ans+=p[i],ans%=mod;
	ans=ans*ans%mod;
	for(int i=1;i<=2*n;i++)ans-=p[i]*p[i]%mod,ans+=p[i],ans=(ans%mod+mod)%mod;
	for(auto &pr:st){
		auto &[x,y]=pr;
		if(x==y)continue;
		ans-=2*p[x]*p[y]%mod;
		ans+=2*(p[x]+p[y]-1)%mod;ans=(ans%mod+mod)%mod;
	}
	cout<<ans<<endl;
	return 0;
}
```

[AC 记录](https://atcoder.jp/contests/abc488/submissions/81475812)

---

### 题解 9：ABC488F ！？期期？！

- 作者：hlw7902（UID 970712）
- 发布时间：2026-12-13 11:55
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/pmr81hdq

[更差的阅读体验](https://www.cnblogs.com/hlw7902/p/23957967)

期望好题啊。

设 $x_i$ 表示是否存在 $i$ 这个数字，$X=\sum_{i=1}^{2n}x_i$。根据期望的线性性：

$$$E(X^2)=E(\sum_{i=1}^{2n}x_i^2+\sum_{i\ne j}x_ix_j)=\sum_{i=1}^{2n}E(x_i^2)+\sum_{i\ne j}E(x_ix_j)$$$

因为 $x_i\in \{0,1\}$，所以 

$$$\sum_{i=1}^{2n}E(x_i^2)=\sum_{i=1}^{2n}E(x_i)$$$

即求 $i$ 出现的概率。这个是简单的：

- 假如存在 $A_j=B_j=i$，则 $E(x_i)=1$。
- 否则设他出现了 $cnt$ 次，则 $E(x_i)=1-(\frac{1}{2})^{cnt}$。

那么难点在于求 $\sum_{i\ne j}E(x_ix_j)$ 了。但是，我们发现绝大多数情况下 $i,j$ 是独立的，而有些情况下是不独立的。对于独立的情况，当且仅当不存在同时有 $i,j$ 的牌，所以可以直接把期望乘起来：
$$$E(x_ix_j)=E(x_i)E(x_j)$$$

对于不独立的情况，便存在同时有 $i,j$ 的牌。我们将式子变形一下试试：

$$$E(x_ix_j)=E((1-x_i)(1-x_j))+E(x_i)+E(x_j)-1$$$

发现此时 $x_i,x_j$ 必有一个是 $1$，所以 $(1-x_i)(1-x_j)=0$。则原式可以直接变成：

$$$E(x_ix_j)=E(x_i)+E(x_j)-1$$$

这样就好看多了。方便起见，设 $S=\{(A_i,B_i),(B_i,A_i)|A_i\ne B_i\}$，则

$$$
\sum_{i\ne j}E(x_ix_j)=\sum_{i\ne j}E(x_i)E(x_j)+\sum_{(i,j)\in S}(E(x_i)+E(x_j)-1-E(x_i)E(x_j))\\
=\sum_{i\ne j}E(x_i)E(x_j)-\sum_{(i,j)\in S}(1-E(x_i))(1-E(x_j))\\
=(\sum_{i=1}^{2n}E(x_i))^2-\sum_{i=1}^{2n}E(x_i)^2-\sum_{(i,j)\in S}(1-E(x_i))(1-E(x_j))
$$$

然后把两大块加起来就做完了。时间复杂度 $\Omicron(N)$。

:::success[[Submission](https://atcoder.jp/contests/abc488/submissions/81469694) & Code]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
typedef long long ll;
typedef pair<int,int> pii;
const int N=4e5+10,mod=998244353;
int t,n,a[N],b[N],cnt[N],all[N],rpo[N],e[N],ans;
set<pii> st;
void ini(){
	rpo[0]=1;rpo[1]=499122177;
	for(int i=2;i<=4e5;i++)rpo[i]=rpo[i-1]*rpo[1]%mod;
}
signed main(){
	ini();
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>a[i]>>b[i];
		cnt[a[i]]++,cnt[b[i]]++;
		if(a[i]==b[i])all[a[i]]=1;
	}
	for(int i=1;i<=2*n;i++){ 
		if(all[i])e[i]=1;
		else e[i]=(1-rpo[cnt[i]]+mod)%mod;
		ans=(ans+e[i])%mod;
	}
	ans=ans*ans%mod;
	for(int i=1;i<=2*n;i++)ans=(ans+e[i]-e[i]*e[i])%mod;
	for(int i=1;i<=n;i++){
		if(a[i]==b[i])continue;
		st.insert({a[i],b[i]});
		st.insert({b[i],a[i]}); 
	}
	for(auto i:st){
		int u=i.first,v=i.second;
		ans-=(1-e[u])%mod*(1-e[v])%mod;
		ans=(ans%mod+mod)%mod;
	}
	cout<<ans%mod;
	return 0;
}
```
:::

---

### 题解 10：AT_abc488_f

- 作者：jojo222（UID 1046434）
- 发布时间：2026-12-13 20:27
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/htw7d4jm

设 $a_i$ 代表 $i$ 是否存在，则
$$\begin{aligned}X^2&=(\sum_{i=1}^na_i)^2\\&=\sum_{i=1}^na_i^2+\sum_{i<j}2a_ia_j\\&=\sum_{i=1}^na_i+2\sum_{i<j}a_ia_j\end{aligned}$$
所以 $\displaystyle\mathbb{E}(X^2)=\sum_{i=1}^n\mathbb{E}(a_i)+2\sum_{i<j}\mathbb{E}(a_ia_j)$。

设 $d_i$ 代表 $i$ 的度数，则 $\displaystyle\mathbb{E}(a_i)=1-\frac1{2^{d_i}}$（有自环则是 $1$）。

如果 $i$ 和 $j$ 没有连边，那么 $\displaystyle\mathbb{E}(a_ia_j)=\mathbb{E}(a_i)\mathbb{E}(a_j)$，如果连了 $w$ 条边：
- 都选了 $i$：$\displaystyle\frac1{2^w}\times(1-\frac1{2^{d_j-1}})$；
- 都选了 $j$：$\displaystyle\frac1{2^w}\times(1-\frac1{2^{d_i-1}})$；
- $i$ 和 $j$ 都有：$\displaystyle1-\frac1{2^{w-1}}$。

先假装都没有连边，则 $\displaystyle\sum_{i<j}\mathbb{E}(a_ia_j)=\frac12\{
[\sum_{i=1}^n\mathbb{E}(a_i)]^2-\sum_{i=1}^n\mathbb{E}(a_i)^2\}$。

再遍历每个连边的点对，进行修正。
```cpp
int n, x, y, s, ans, d[45n], a[45n];
bool vis[45n];
map<pii, int> mp;
signed main()
{
	read(n);
	rep(i, 1, n)
	{
		read(x, y);
		if(x == y) vis[x] = 1;
		else
		{
			if(x > y) swap(x, y);
			d[x]++, d[y]++, mp[{x, y}]++;
		}
	}
	rep(i, 1, n << 1)
	{
		a[i] = vis[i] ? 1 : (1 - qpow(i2, d[i], m99) + m99) % m99;
		ans = (ans + a[i]) % m99, s = (s + a[i] * a[i]) % m99;
	}
	x = (ans * ans - s) % m99 * i2 % m99;
	for(auto [_, w] : mp)
	{
		auto [u, v] = _;
		x = (x - a[u] * a[v] % m99 + m99) % m99;
		x = (x + 1 - qpow(i2, w - 1, m99) + m99) % m99;
		int y = vis[u] ? 1 : (1 - qpow(i2, d[u] - w, m99) + m99) % m99,
			z = vis[v] ? 1 : (1 - qpow(i2, d[v] - w, m99) + m99) % m99;
		x = (x + qpow(i2, w, m99) * (y + z)) % m99;
	}
	write((ans + x + x) % m99);
	return 0;
}
```

---

### 题解 11：AT_abc488_f [ABC488F] Visible Number

- 作者：Big_Cake_awa（UID 1529225）
- 发布时间：2026-12-13 10:57
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/fr01o4o0

神秘题。

直接做没啥前途，考虑拆贡献。假设 $I_i$ 表示数字 $i$ 是否出现，显然 $x=\sum_{i=1}^{2n}I_i$。于是平方就有：

$$
X^2=\sum_{i=1}^{2n}I_i+2\sum_{1\le i<j\le 2n}I_iI_j
$$

则：

$$
E[X^2]=\sum_{i=1}^{2n}P(I_i=1)+2\sum_{1\le i<j\le 2n}P(I_i=I_j=1)
$$

对于第一个部分，我们需要知道 $i$ 出现的概率。正难则反，可以计算出 $w_i$ 为 $i$ 不出现的概率。

对于第二个部分，容斥一下得到：

$$
2\sum_{1\le i<j\le 2n}1-w_i-w_j+P(I_i=I_j=0)
$$

对于 $P(I_i=I_j=0)$，讨论一下：

- 如果 $i,j$ 有卡牌连接，显然为 $0$；
- 否则为 $w_iw_j$。

合并这几项，得到答案：

$$
\sum_{i=1}^{2n}(1-w_i)+2\left[\sum_{1\le i<j\le 2n}(1-w_i)(1-w_j)-\sum_{x=1}^nw_{a_x}w_{b_x}\right]
$$

要对 $a_x,b_x$ 去重，所以是 $O(n\log n)$ 的。

:::success[AC code]
```cpp
const int N = 2e5 + 8;
const int p = 998244353;
const int inv2 = 499122177;
int n;
int a[N], b[N];
vector<int> G[N << 1];
int w[N << 1];
ll ans;
int main()
{
	read(n);
	rep(i, 1, n * 2) w[i] = 1;
	rep(i, 1, n) {
		read(a[i]), read(b[i]);
		if(a[i] == b[i]) w[a[i]] = 0;
		else w[a[i]] = 1ll * w[a[i]] * inv2 % p, w[b[i]] = 1ll * w[b[i]] * inv2 % p;
		if(a[i] > b[i]) G[a[i]].pb(b[i]);
		if(a[i] < b[i]) G[b[i]].pb(a[i]);
	}
	ll sum = 0;
	rep(i, 1, n * 2) {
		ans = (ans + 1 + p - w[i]) % p;
		ll tmp = sum * (1 + p - w[i]) % p;
		sort(G[i].begin(), G[i].end());
		G[i].erase(unique(G[i].begin(), G[i].end()), G[i].end());
		for(auto j: G[i]) tmp = (tmp + p - 1ll * w[j] * w[i] % p) % p;
		ans = (ans + tmp * 2 % p) % p;
		sum = (sum + p + 1 - w[i]) % p;
	}
	print(ans);
	return 0;
}
```
:::

---

### 题解 12：题解：AT_abc488_f [ABC488F] Visible Numbers

- 作者：Falling_Finch（UID 663291）
- 发布时间：2026-12-14 21:09
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/wufqthv5

假设 $a_i$ 表示 $i$ 这个数是否出现，那么不同的数的数量 $X$ 等于 $\sum_{i=1}^{2n} a_i$。需要求出 $X^2$。

$$
\begin{aligned}

X^2 &= \sum_{i=1}^{2n} a_i^2 + 2\sum_{i=1}^{2n} \sum_{j=i+1}^{2n} a_i a_j\\ &= \sum_{i=1}^{2n} a_i + 2\sum_{i=1}^{2n} \sum_{j=i+1}^{2n} a_i a_j

\end{aligned}
$$

所以只需要求出每一个数单独的概率和每一对数出现的概率。

对于一个单独的数，假设有一张牌正反面都是它，那么出现概率为 $1$。否则，假设出现在 $p$ 张牌上面，那么出现概率是 $1-\frac{1}{2^p}$。

两个数同时出现，使用容斥，相当于 $1$ 减去分别不出现的概率加上同时不出现的概率。对于同时不出现的概率，如果有一个牌正反面分别是这两个数，同时不出现的概率是 $0$，否则两个数不出现是两个独立事件，同时发生的概率是分别发生的概率的乘积。

注意到枚举数对是 $O(N^2)$ 的。但是因为大部分数对的贡献就是分别的不出现概率的乘积所以预处理不出现概率的和然后去掉出现在同一张牌上面的数对的贡献就可以了。注意到出现在同一张牌上面的数对最多 $O(N)$ 个。

最后假设 $p_i$ 表示 $i$ 不出现的概率，$E$ 表示牌的数对的集合，$S$ 表示 $\sum_{i=1}^{2n} p_i$，那么答案是

$$
(2n-S)+2\left(
\binom {2n}{2}-(2n-1)S+\frac{S^2-\sum_{i=1}^{2n} p_i^2}{2}-\sum_{(u,v)\in E} p_up_v
\right)
$$

### 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
typedef pair<ll,ll> PII;
const ll MOD=998244353;
const int N=4e5+9;
ll qmi(ll a,ll b,ll p){
    ll res=1;
    while(b){
        if(b&1) res=res*a%p;
        a=a*a%p;
        b>>=1;
    }
    return res;
}
ll n,a[N],b[N],p[N],cnt[N];
set<PII> s;
int main() {
    ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);
    cin>>n;for(int i=1;i<=n;i++) cin>>a[i]>>b[i],s.insert(make_pair(min(a[i],b[i]),max(a[i],b[i]))),cnt[a[i]]++,cnt[b[i]]++;
    ll inv2=qmi(2,MOD-2,MOD),ans=0,res=(2*n)*(2*n-1)%MOD*inv2%MOD;
    for(int i=1;i<=2*n;i++)if(!s.count(make_pair(i,i)))p[i]=qmi(inv2,cnt[i],MOD),ans=(ans+p[i])%MOD;
    res=(res-ans*(2*n-1)%MOD+inv2*ans%MOD*ans%MOD)%MOD;
    for(int i=1;i<=2*n;i++) res=(res-p[i]*p[i]%MOD*inv2%MOD)%MOD;
    set<PII>::iterator it;
    for(it=s.begin();it!=s.end();it++)
        if((*it).first!=(*it).second) res=(res-p[(*it).first]*p[(*it).second]%MOD)%MOD;
    cout<<(((2*n-ans)+res*2%MOD)%MOD+MOD)%MOD<<endl;
    return 0;
}
```

---

### 题解 13：题解：AT_abc488_f [ABC488F] Visible Numbers

- 作者：paulpao（UID 717437）
- 发布时间：2026-12-14 17:01
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1mkneyl3

### Solution
首先令 $x_i$ 为 $i$ 这个数是否出现，出现即为 $1$，否则为 $0$，则 $X=\sum_{i=1}^{2n}x_i$，
$$
\begin{aligned}
E[X^2]&=E[(\sum_{i=1}^{2n} x_i)^2]\\
&=E[\sum_{i=1}^{2n}x_i^2+\sum_{i\ne j}x_ix_j]\\
&=\sum_{i=1}^{2n}E[x_i]+\sum_{i\ne j}E[x_ix_j]
\end{aligned}
$$
$E[x_i]=\operatorname{Pr}(x_i=1)$，容易计算，考虑如何计算 $E[x_ix_j]$，$E[x_ix_j]=\operatorname{Pr}(x_i=1,x_j=1)=1-\operatorname{Pr}(x_i=0)-\operatorname{Pr}(x_j=0)+\operatorname{Pr}(x_i=0,x_j=0)$，对于最后一项，如果存在一张卡一面是 $x_i$ 一面是 $x_j$，为 $0$，否则为 $\operatorname{Pr}(x_i=0)\operatorname{Pr}(x_j=0)$。

现在目标是快速计算所有 $(i,j)$ 期望之和，前三项容易拆贡献计算，最后一项考虑如下方法：
$$
\begin{aligned}
\sum_{i=1}^{2n}\sum_{j\ne i}\operatorname{Pr}(x_i=0)\operatorname{Pr}(x_j=0)&=(\sum_{i=1}^{2n}\operatorname{Pr}(x_i=0))^2-\sum_{j=1}^{2n}\operatorname{Pr}(x_j=0)^2
\end{aligned}
$$
这个容易 $O(n)$ 计算，然后我们在这个基础上修正同一张卡上两个点的贡献：
$$
\sum_{i=1}^{n}[a_i\ne b_i](-\operatorname{Pr}(x_{a_i}=0)\operatorname{Pr}(x_{b_i}=0))
$$
把这一项加上即为答案，这个也容易 $O(n)$。

### Code
```cpp
#include<iostream>
#include<unordered_map>
#define int long long
using namespace std;
const int N=2e5+5;
int a[N],b[N],n;
const int mod=998244353,inv2=(mod+1)/2;
int pos[N*2];
unordered_map<int,bool> mp[2*N];
signed main(){
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>a[i]>>b[i];
	}
	for(int i=1;i<=2*n;i++){
		pos[i]=1;
	}	
	for(int i=1;i<=n;i++){
		if(a[i]==b[i]){
			pos[a[i]]=0;
		}
		else{
			pos[a[i]]*=inv2;
			pos[a[i]]%=mod;
			pos[b[i]]*=inv2;
			pos[b[i]]%=mod;
		}
	}
	int p1=0,p2=0,sump=0,sumq=0;
	for(int i=1;i<=2*n;i++){
		sump+=pos[i];
		sump%=mod;
		sumq+=pos[i]*pos[i]%mod;
		sumq%=mod;
		p1+=(1-pos[i]+mod)%mod;
		p1%=mod;
	}
	int m=2*n;
	p2+=(m-1)*m%mod;
	p2-=(m-1)*2*sump%mod;
	p2=(p2%mod+mod)%mod;
	p2+=(sump*sump%mod)-sumq;
	p2=(p2%mod+mod)%mod;
	for(int i=1;i<=n;i++){
		if(a[i]!=b[i]&&mp[min(a[i],b[i])][max(a[i],b[i])]==0){
			p2-=2*pos[a[i]]*pos[b[i]]%mod;
			mp[min(a[i],b[i])][max(a[i],b[i])]=1;
			p2=(p2%mod+mod)%mod;
		}
	}
	cout<<(p1+p2)%mod;
	return 0;
} 
```

---

### 题解 14：题解：ABC488F

- 作者：xuz_true（UID 1727687）
- 发布时间：2026-12-12 21:40
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/y4y9lum6

### 题目大意

有 $n$ 张卡片，每张卡片的正面和背面各有一个数字，每张牌有 $\frac{1}{2}$ 概率正面向上，$\frac{1}{2}$ 概率反面向上，求最终向上的不同数字种类数平方的期望值。

### 思路

这里我令 $p_x$ 为数字 $x$ 最终是否**不**出现，若不出现为 $1$，否则为 $0$，$X$ 为最终向上的不同数字种类数。设数字种类数为 $M$，为方便使 $M=2\times n$。

然后作一些基本推导：

$$
\begin{aligned}
X&=\sum_{x=1}^{M}{(1-p_x)} \\
&=M-\sum_{x=1}^{M}{p_x}
\end{aligned}
$$

由于最终要求平方，两边平方得：

$$
\begin{aligned}
X^2&=(M-\sum_{x=1}^{M}{p_x})^2 \\
&=M^2-2\times M\times\sum_{x=1}^{M}{p_x}+(\sum_{x=1}^{M}{p_x})^2 \\
&=M^2-2\times M\times\sum_{x=1}^{M}{p_x}+\sum_{x=1}^{M}{{p_x}^2}+\sum_{x\ne y}{p_x\times p_y}
\end{aligned}
$$

由于 $p_x$ 只取 $0$ 和 $1$，将 ${p_x}^2$ 换成 $p_x$。

$$
\begin{aligned}
X^2&=M^2-(2\times M-1)\times\sum_{x=1}^{M}{p_x}+\sum_{x\ne y}{p_x\times p_y}
\end{aligned}
$$

好像有点推不下去了，那直接两边取期望，再利用期望的性质得到下式：

$$
\begin{aligned}
E(X^2)&=M^2-(2\times M-1)\times\sum_{x=1}^{M}{E(p_x)}+\sum_{x\ne y}{E(p_x\times p_y)}
\end{aligned}
$$

考虑 $E(p_x)$。这是容易的。

- 若存在一张卡片，正反都是 $x$，那么 $x$ 必然出现，即 $E(p_x)=0$。
- 否则，设有 $k$ 张卡片上出现了 $x$，则 $p_x=\frac{1}{2^k}$。

然后再考虑 $E(p_x\times p_y)$。

- 发现当不存在一张卡片同时包含 $x$ 和 $y$ 时，$p_x$ 和 $p_y$ 是相互独立的，直接 $E(p_x)\times E(p_y)$ 即可。
- 若存在一张卡片同时包含 $x$ 和 $y$，那么直接不存在既不包含 $x$ 也不包含 $y$ 情况，$E(p_x\times p_y)=0$。

$E(p_x)$ 暴力求解即可。问题出在 $E(p_x\times p_y)$ 暴力去做是 $O\big(n^2\big)$ 的。

带分讨的东西不太好搞，先考虑不存在一张卡片同时包含 $x$ 和 $y$ 的情况如何处理。

那么就是按照下面这么推：

$$
\begin{aligned}
\sum_{x\ne y}{E(p_x\times p_y)}&=\sum_{x\ne y}{(E(p_x)\times E(p_y))} \\
&=(\sum_{x=1}^{M}{E(p_x)})^2-\sum_{x=1}^{M}{E(p_x)^2}
\end{aligned}
$$

然后考虑存在一张卡片同时包含 $x$ 和 $y$ 的情况。这种情况值为 $0$，即需要减去其贡献。

由于卡片是 $n$ 张，直接搞个 `map` 存一下需要减去贡献的项即可。设总贡献为 $S$。

令 $res=\sum_{x=1}^{M}{E(p_x)}$，$sum=\sum_{x=1}^{M}{E(p_x)^2}$。

则最终答案为：

$$
\begin{aligned}
ans=M^2-(2\times M-1)\times res+res^2-sum-S
\end{aligned}
$$

还有什么地方讲得不清楚就看代码吧。

:::success[AC code]
```cpp
#include <bits/stdc++.h>
using namespace std;
#define N 200005
const int maxn = 200000;
const int mod = 998244353;
typedef long long ll;
int n,a[N],b[N],c[2*N];ll p[2*N],pw[N],ans,res,sum,S;
//c为数字出现次数，pw为2的幂次
map<pair<int,int>,bool>mp;
inline ll qpow(ll x,ll y){ll r=1;for(;y;y>>=1,x=x*x%mod)if(y&1)r=r*x%mod;return r;}
//快速幂
inline ll inv(ll x){return qpow(x,mod-2);}
//逆元
inline void add(ll &x,ll y){x+=y;if(x>=mod)x-=mod;if(x<0)x+=mod;}
//x+=y并取模
inline void init(){pw[0]=1;for(int i=1;i<=maxn;i++)pw[i]=pw[i-1]*2%mod;}
//预处理2^k
int main(){
    ios::sync_with_stdio(false);
    cin.tie(0),cout.tie(0);init();cin>>n;
    for(int i=1;i<=n;i++)cin>>a[i]>>b[i];
    for(int i=1;i<=n;i++){
        if(a[i]==b[i])p[a[i]]=1;
        else mp[{min(a[i],b[i]),max(a[i],b[i])}]=1,c[a[i]]++,c[b[i]]++;
    }
    for(int i=1;i<=2*n;i++){if(p[i]==0)p[i]=inv(pw[c[i]]);else p[i]=0;}
    //这里的p[i]是题解中的E(p[i])
    add(ans,4LL*n*n%mod);for(int i=1;i<=2*n;i++)add(res,p[i]),add(sum,p[i]*p[i]%mod);
    add(ans,-res*(4*n-1)%mod);
    for(auto it:mp){
        int x=it.first.first,y=it.first.second;
        add(S,p[x]*p[y]%mod);
        //计算需要减去的贡献
        //原来是p[x]*p[y]，现在是0
    }
    add(ans,(res*res%mod-sum-2*S%mod)%mod);
    //(x,y)和(y,x)都要减一遍，因此2*S对应题解中的S
    cout<<ans<<'\n';
    return 0;
}
```
:::

---

### 题解 15：题解：AT_abc488_f [ABC488F] Visible Numbers

- 作者：Hamburger999（UID 1045301）
- 发布时间：2026-12-13 10:13
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ltewmkfk

$X^2$ 不好直接做，注意到

$$X^2=\sum_{i=1}^{2n}\sum_{j=1}^{2n}f_i \cdot f_j$$

其中若最终 $i$ 出现了，则 $f_i=1$，否则 $f_i=0$。 

我们设 $g_i=1-f_i$。即若 $i$ **不出现**，则 $g_i=1$，否则 $g_i=0$。此时 $f_i \cdot f_j=(1-g_i) \cdot (1-g_j) = 1-g_i-g_j+g_i \cdot g_j$。

此时

$$
\begin{aligned}
\mathbb E[X^2]&=\sum_{i=1}^{2n}\sum_{j=1}^{2n} \mathbb E[f_i \cdot f_j] \\
&=\sum_{i=1}^{2n} \sum_{j=1}^{2n} \mathbb E[1-g_i-g_j+g_i \cdot g_j] \\
&= 4n^2-4n \cdot \sum_{i=1}^{2n} \mathbb E[g_i] + \sum_{i=1}^{2n} \sum_{j=1}^{2n} \mathbb E[g_i \cdot g_j]
\end{aligned}
$$

考虑 $g_i$ 的期望：

+ 若存在一张卡牌两面均为 $i$，则无论这张卡牌翻到那面 $i$ 都出现，故 $\mathbb E[g_i]=0$；
+ 否则，若有 $c_i$ 张卡牌出现 $i$，则它们均翻到与 $i$ 相反面时 $i$ 才不出现，故 $\mathbb E[g_i]=2^{-c_i}$。

考虑 $g_i \cdot g_j$ 的期望：

+ 当 $i=j$ 时，考虑的是同一个数，显然 $\mathbb E[g_i^2]=\mathbb E[g_i]$。
+ 否则若存在一张卡牌一面是 $i$，另一面是 $j$，则 $i,j$ 两者至少出现一个，故 $\mathbb E[g_i \cdot g_j]=0$；
+ 否则包含 $i$ 的卡牌和包含 $j$ 的卡牌不重复，变量 $g_i,g_j$ 互相独立，$\mathbb E[g_i \cdot g_j]=\mathbb E[g_i] \cdot \mathbb E[g_j]$。

综上 

$$
\begin{aligned}
\mathbb E[X^2]&= 4n^2-4n \cdot \sum_{i=1}^{2n} \mathbb E[g_i] + \sum_{i=1}^{2n} \sum_{j=1}^{2n} \mathbb E[g_i \cdot g_j] \\
&=4n^2-4n \cdot \sum_{i=1}^{2n} \mathbb E[g_i]+ \sum_{i=1}^{2n} \mathbb E[g_i^2] + 2 \cdot \sum_{1 \le i < j \le 2n} \mathbb E[g_i \cdot g_j] \\
&= 4n^2-(4n-1) \cdot \sum_{i=1}^{2n} \mathbb E[g_i] + 2 \cdot \sum_{1 \le i < j \le 2n} \mathbb E[g_i] \cdot \mathbb E[g_j] - 2 \cdot \sum_{(i,j) \in T} \mathbb E[g_i] \cdot \mathbb E[g_j] \\
&= 4n^2-(4n-1) \cdot \sum_{i=1}^{2n} \mathbb E[g_i] + \left(\sum_{i=1}^{2n} \mathbb E[g_i]\right)^2-\sum_{i=1}^{2n} \mathbb E[g_i]^2 - 2 \cdot \sum_{(i,j) \in T} \mathbb E[g_i] \cdot \mathbb E[g_j]
\end{aligned} 
$$

其中 $T$ 为出现过的，两面不同的卡牌集合。这里的 $(i,j)$ 为无序对。

时间复杂度 $O(n \log n)$，因为求 $\displaystyle \sum_{(i,j) \in T} \mathbb E[g_i] \cdot \mathbb E[g_j]$ 的时候需要对卡牌去重。

[submisson](https://atcoder.jp/contests/abc488/submissions/81445692)

---

### 题解 16：题解：AT_abc488_f [ABC488F] Visible Numbers

- 作者：_CuteRalsei_（UID 1293987）
- 发布时间：2026-12-13 14:09
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1koeojfw

设 $x_i$ 为 $[i\in S]$。$S$ 为所选集合。$X=\displaystyle\sum_{i=1}^nx_i$。

设 $E[x_i]$ 表示 $i$ 出现的概率。


设 $m=2n$。


若存在 $a_i=b_i$ 则 $E[x_{a_i}]=1$。

否则设 $i$ 的出现次数为 $t_i$，那么 $E[x_{a_i}]=1-\left(\dfrac 12\right)^{t_i}$。（很好理解，就是 $1$ 减去每个都不出现的概率）

$\displaystyle E[X]=\sum_{i=1}^mE[x_i]$。


设 $Y=\displaystyle\sum _{i=1}^mx_i^2,Z=\sum_{i=1}^m\sum_{j\neq i}x_ix_j$，则：


$$

  E[X^2]=E[Y]+E[Z]

$$

然后就是计算这两个：
- $E[Y]=\displaystyle\sum_{i=1}^mE[x_i^2]$，由于 $x_i\in[0,1]$ 所以 $x_i=x_i^2$。所以 $E[Y] = E[X]$。

然后需要计算 $E[x_ix_j]$。
- 若不存在同时包含 $i,j$ 的，那么 $x_i,x_j$ 无关。$E[x_ix_j]=E[x_i]E[x_j]$。
- 否则，$E[(1-x_i)(1-x_j)]=0$。由于 $(1-x_i)(1-x_j)=1-x_i-x_j+x_ix_j$，所以一定有 $E[x_i]+E[x_j]+E[(1-x_i)(1-x_j)]-1=E[x_ix_j]$，所以 $E[x_ix_j]=E[x_i]+E[x_j]-1$。


设 $S$ 集合包含了所有同时出现的对。

$$
\begin{aligned}
E[Z]&=\sum_{i\neq j}E[x_i]E[x_j]+\sum_{(i,j)\in S}E[x_i]+E[x_j]-1-E[x_i]E[x_j]\\&=\sum_{i\neq j}E[x_i]E[x_j]\red -\sum_{(i,j)\in S}(1-E[x_i])(1-E[x_j])\\&=E[X]^2-\sum_{i=1}^mE[x_i]^2-\sum_{(i,j)\in S}(1-E[x_i])(1-E[x_j])
\end{aligned}
$$

```cpp
#include<bits/stdc++.h>
using namespace std;
#define fir(i, l, r) for(int i = l; i <= (int) r; i++)
#define fpr(i, r, l) for(int i = r; i >= (int) l; i--)
#define full(v) v.begin(), v.end()
#define endl '\n'
#define int long long
const int maxn = 8e5 + 10;
const int mod = 998244353;
const int inv2 = 499122177;
int qpow(int a, int b){
	if(b <= 1) return b ? a : 1;
	int h = qpow(a, b >> 1);
	return h * h % mod * (b & 1 ? a : 1) % mod;
}
int E[maxn], a[maxn], b[maxn], t[maxn];
set <pair <int, int>> s;
signed main(){
	ios :: sync_with_stdio(0);
	cin.tie(0), cout.tie(0);
	// freopen(".in", "r", stdin);
	// freopen(".out", "w", stdout);
	int n;
	cin >> n;
	fir(i, 1, n){
		cin >> a[i] >> b[i];
		if(a[i] == b[i]) E[a[i]] = 1;
		else s.emplace(a[i], b[i]), s.emplace(b[i], a[i]), t[a[i]]++, t[b[i]]++;;
	}
	int EX = 0, EY = 0, EZ = 0;
	fir(i, 1, n * 2) if(! E[i]) E[i] = 1 - qpow(inv2, t[i]);
	fir(i, 1, n * 2) EX += E[i], EX %= mod; EY = EX;
	EZ = EX * EX % mod;
	fir(i, 1, n * 2) EZ -= E[i] * E[i] % mod, EZ %= mod; 
	for(auto [i, j] : s){
		EZ -= (1 - E[i]) * (1 - E[j]) % mod;
		EZ %= mod;
	}
	cout << ((EY + EZ) % mod + mod) % mod;
	return 0;
}

```

---

### 题解 17：题解：AT_abc488_f [ABC488F] Visible Numbers

- 作者：Bestart（UID 1062290）
- 发布时间：2026-12-13 14:09
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8kic3y62

以下为错解。

一个自然的想法是记 $V_i$ 为选择的数，$X_i=[V_i\neq V_{i+1}]$。

但是这样子非常诡异，没有任何独立性可以让我们拆式子。

---

以下为正解。

重新考虑一个事件，记 $X_i$ 表示选择数的集合中出现 $i$ 则为 $1$，否则为 $0$，那么有

$$
X_i\in\set{0,1}\implies \mathbb{E}\left[X_i^2\right]=\mathbb{E}\left[X_i\right]\\
X=\sum_{i=1}^{2N}X_i\\
$$

由此，得

$$
\begin{aligned}
\mathbb{E}\left[X^2\right]
&=\mathbb{E}\left[\left(\sum_{i=1}^{2N}X_i\right)^2\right]\\
&=\sum_{i=1}^{2N}\mathbb{E}\left[X_i^2\right]+\sum_{i\neq j}\mathbb{E}\left[X_iX_j\right]\\
&=\sum_{i=1}^{2N}\mathbb{E}\left[X_i\right]+\sum_{i\neq j}\mathbb{E}\left[X_i\right]\mathbb{E}\left[X_j\right]-\sum_{(i,j)\in S}\mathbb{E}\left[X_i\right]\mathbb{E}\left[X_j\right]+\sum_{(i,j)\in S}\mathbb{E}\left[X_iX_j\right]\\
\end{aligned}
$$

其中 $S$ 为不满足事件 $X_i,X_j$ 独立的 $(i,j)$。

---

先考虑计算 $\mathbb{E}\left[X_i\right]$。

- 若存在 $p$ 使得 $(A_p,B_p)=(i,i)$，那么无论如何都有 $X_i=1$，此时 $\mathbb{E}\left[X_i\right]=1$。
- 否则，记 $i$ 在 $A,B$ 中出现得次数为 $T_i$，那么有 $\mathbb{E}\left[X_i\right]=\Pr(X_i=1)=1-\left(\frac{1}{2}\right)^{T_i}$。

---

然后考虑计算集合 $S$ 的贡献。

考虑互不独立的 $X_i,X_j$ 满足什么条件，自然是存在 $(A_p,B_p)=(i,j)$ 或者 $(B_p,A_p)=(i,j)$。

于是 $|S|$ 为 $\mathcal O(N)$ 可以枚举 $(i,j)\in S$。

考虑这个 $\mathbb{E}\left[X_iX_j\right]$ 怎么算。

因为存在 $(A_p,B_p)=(i,j)$，所以 $X_i,X_j$ 中至少有一个为 $1$。也就是说

$$
(1-X_i)(1-X_j)=0\implies \mathbb{E}[(1-X_i)(1-X_j)]=0
$$

于是有

$$
\begin{aligned}
\mathbb{E}\left[X_iX_j\right]
&=\mathbb{E}\left[(1-X_i)(1-X_j)\right]+\mathbb{E}\left[X_i\right]+\mathbb{E}\left[X_j\right]-\mathbb{E}\left[1\right]\\
&=\mathbb{E}\left[X_i\right]+\mathbb{E}\left[X_j\right]-1\\
\end{aligned}	
$$

然后模拟上述过程即可。

注意，集合 $S$ 需要进行去重操作。

时间复杂度 $\mathcal O(N\log N)$。瓶颈在于去重。

:::success[代码]

```cpp
/*

Start Code At <DATETIME> .

Code by Bestart (luogu uid : 1062290) .

*/

#include <bits/stdc++.h>
#define gc() (p1 == p2 && (p2 = (p1 = buf) + fread(buf, 1, fread_cnt, stdin), p1 == p2) ? EOF : *p1 ++)

using namespace std ;

using db = double ;
using ll = long long ;
using ldb = long double ;
using uint = unsigned int ;
using ull = unsigned long long ;

#define inline
//#define int long long

mt19937_64 rnd(chrono :: system_clock :: now() .time_since_epoch() .count()) ;
const size_t fread_cnt = 1<<20 ;
const size_t MN = 1e6 + 10 ;
const int mod = 998244353 ;
//const int inf = 1e9 + 7 ;
const ll inf = 1e18 ;

char buf[fread_cnt] , *p1 = buf , *p2 = buf ;

template<typename T=int>
inline T read()
{
	T x = 0 ;  bool f = 0 ;  char ch = gc() ;
	while(ch < '0' || ch > '9')  f ^= ch == '-' , ch = gc() ;
	while(ch >= '0' && ch <= '9')  x = (x << 3) + (x << 1) + (ch ^ 48) , ch = gc() ;
	return f ? -x : x ;
}


const ll inv2 = 499122177 ;

inline ll qpow (ll a , ll b = mod-2 , int p = mod) {
	ll res = 1 ;  a %= p ;
	while(b) {
		if(b & 1)  res = res * a % p ;
		a = a * a % p , b >>= 1 ;
	}
	return res ;
}

struct node {
	int a , b ;
	node() { a = b = 0 ; }
	node(int _a , int _b) : a(_a) , b(_b) {}
	bool operator < (const node &v) const {return a == v.a ? b < v.b : a < v.a ;}
	bool operator == (const node &v) const {return a == v.a && b == v.b ;}
} p[MN] ;

ll E[MN] , sum[MN] , ans ;
int n , pcnt , a[MN] , b[MN] , t[MN] ;

inline bool solve()
{
	
	cin >> n ;
	for(int i = 1 ; i <= n ; ++ i)  cin >> a[i] >> b[i] ;
	for(int i = 1 ; i <= n ; ++ i)  if(a[i] == b[i])  E[a[i]] = 1 ;
	for(int i = 1 ; i <= n ; ++ i)  if(a[i] != b[i])  ++ t[a[i]] , ++ t[b[i]] ;
	for(int i = 1 ; i <= n*2 ; ++ i)  if(E[i] != 1)  E[i] = (1+mod-qpow(inv2,t[i])) % mod ;
	for(int i = 1 ; i <= n*2 ; ++ i)  (ans += E[i]) %= mod , sum[i] = (sum[i-1]+E[i]) % mod ;
	for(int i = 1 ; i <= n*2 ; ++ i)  (ans += E[i]*sum[i-1]%mod*2%mod) %= mod ;
	for(int i = 1 ; i <= n ; ++ i)  if(a[i] != b[i])  p[++pcnt] = node(a[i],b[i]) , p[++pcnt] = node(b[i],a[i]) ;
	sort(p+1 , p+pcnt+1) , pcnt = static_cast<int>(unique(p+1,p+pcnt+1)-p-1) ;
	for(int i = 1 ; i <= pcnt ; ++ i)  (ans += mod-E[p[i].a]*E[p[i].b]%mod) %= mod ;
	for(int i = 1 ; i <= pcnt ; ++ i)  (ans += (E[p[i].a]+E[p[i].b]+mod-1)%mod) %= mod ;
	cout << ans << '\n' ;
	
	return 0 ;
}

signed main()
{
//	freopen(".in" , "r" , stdin) ;
//	freopen(".out" , "w" , stdout) ;
	
	cin .tie(0) -> sync_with_stdio(0) ;
	
//	system("fc .out .ans") ;
	
//	int __T_ ;  cin >> __T_ ;  while(__T_ --)  solve() ;
	
//	while(!solve()) ;
	
	solve() ;
	
	return 0 ;
}

```

:::

---

